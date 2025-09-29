import os
import logging
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
from werkzeug.middleware.proxy_fix import ProxyFix
import pytesseract
from PIL import Image
from fuzzywuzzy import fuzz, process
import json
import re
from medicine_db import MEDICINE_DATABASE
from ocr_processor import OCRProcessor

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "mediscope-ai-secret-key")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize OCR processor
ocr_processor = OCRProcessor()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def search_medicine(query, threshold=60):
    """Search for medicine in database using fuzzy matching"""
    if not query:
        return []
    
    # Get all medicine names for fuzzy matching
    medicine_names = list(MEDICINE_DATABASE.keys())
    
    # Use fuzzy matching to find similar names
    matches = process.extract(query, medicine_names, limit=5, scorer=fuzz.partial_ratio)
    
    # Filter matches above threshold and return medicine data
    results = []
    for match in matches:
        match_name, score = match[0], match[1]
        if score >= threshold:
            medicine_data = MEDICINE_DATABASE[match_name].copy()
            medicine_data['name'] = match_name
            medicine_data['match_score'] = score
            results.append(medicine_data)
    
    return results

def extract_medicine_names_from_text(text):
    """Extract potential medicine names from OCR text"""
    if not text:
        return []
    
    # Clean and split text into words
    words = re.findall(r'\b[A-Za-z]+\b', text.upper())
    
    # Remove common non-medicine words
    common_words = {'MG', 'ML', 'TABLET', 'TABLETS', 'CAPSULE', 'CAPSULES', 
                   'SYRUP', 'STRIP', 'PACK', 'MEDICINE', 'PHARMA', 'LTD',
                   'COMPANY', 'MANUFACTURED', 'BY', 'FOR', 'USE', 'ONLY',
                   'EXPIRY', 'DATE', 'BATCH', 'NO', 'LOT', 'MFG', 'EXP'}
    
    filtered_words = [word for word in words if word not in common_words and len(word) > 2]
    
    # Search for each word in medicine database
    potential_medicines = []
    for word in filtered_words:
        matches = search_medicine(word, threshold=70)
        potential_medicines.extend(matches)
    
    # Remove duplicates and sort by match score
    unique_medicines = {}
    for med in potential_medicines:
        if med['name'] not in unique_medicines or med['match_score'] > unique_medicines[med['name']]['match_score']:
            unique_medicines[med['name']] = med
    
    return list(unique_medicines.values())

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    """Handle medicine search by name"""
    medicine_name = request.form.get('medicine_name', '').strip()
    
    if not medicine_name:
        flash('Please enter a medicine name to search.', 'error')
        return redirect(url_for('index'))
    
    # Search for medicine
    results = search_medicine(medicine_name)
    
    if not results:
        flash(f'No medicines found matching "{medicine_name}". Please check the spelling and try again.', 'warning')
        return redirect(url_for('index'))
    
    return render_template('results.html', 
                         results=results, 
                         search_query=medicine_name,
                         search_type='name')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle image upload and OCR processing"""
    if 'file' not in request.files:
        flash('No file selected. Please choose an image to upload.', 'error')
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected. Please choose an image to upload.', 'error')
        return redirect(url_for('index'))
    
    if not allowed_file(file.filename):
        flash('Invalid file type. Please upload PNG, JPG, JPEG, or GIF images only.', 'error')
        return redirect(url_for('index'))
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename or 'uploaded_image.png')
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process image with OCR
        extracted_text = ocr_processor.extract_text(filepath)
        
        if not extracted_text.strip():
            flash('No text could be extracted from the image. Please try uploading a clearer image with visible text.', 'warning')
            os.remove(filepath)  # Clean up
            return redirect(url_for('index'))
        
        # Extract medicine names from OCR text
        results = extract_medicine_names_from_text(extracted_text)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        if not results:
            flash(f'No medicines found in the image text. Extracted text: "{extracted_text[:100]}..."', 'warning')
            return redirect(url_for('index'))
        
        return render_template('results.html', 
                             results=results, 
                             extracted_text=extracted_text,
                             search_type='image')
        
    except Exception as e:
        logging.error(f"Error processing uploaded file: {str(e)}")
        flash('An error occurred while processing the image. Please try again with a different image.', 'error')
        
        # Clean up file if it exists
        try:
            if 'filepath' in locals():
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file.filename or 'uploaded_image.png'))
                if os.path.exists(filepath):
                    os.remove(filepath)
        except:
            pass  # Ignore cleanup errors
        
        return redirect(url_for('index'))

@app.route('/medicine/<medicine_name>')
def medicine_detail(medicine_name):
    """Show detailed information for a specific medicine"""
    if medicine_name not in MEDICINE_DATABASE:
        flash('Medicine not found.', 'error')
        return redirect(url_for('index'))
    
    medicine_data = MEDICINE_DATABASE[medicine_name].copy()
    medicine_data['name'] = medicine_name
    
    return render_template('results.html', 
                         results=[medicine_data], 
                         search_query=medicine_name,
                         search_type='detail')

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    flash('File too large. Please upload an image smaller than 16MB.', 'error')
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return render_template('index.html'), 404

@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors"""
    logging.error(f"Server error: {str(e)}")
    flash('An internal server error occurred. Please try again.', 'error')
    return render_template('index.html'), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
