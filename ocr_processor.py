"""
OCR Processor for Medicine Identification
Handles image preprocessing and text extraction using Tesseract OCR
"""

import os
import logging
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
import re

class OCRProcessor:
    """Handles OCR processing for medicine identification"""
    
    def __init__(self):
        """Initialize OCR processor with optimal settings"""
        # Configure Tesseract path if needed (usually auto-detected)
        pytesseract.pytesseract.tesseract_cmd = r'C:\Users\Abhinav S  Bhat\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

        
        # OCR configuration for better text recognition
        self.ocr_config = '--oem 3 --psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 '
        
    def preprocess_image(self, image_path):
        """
        Preprocess image to improve OCR accuracy
        """
        try:
            # Open and convert image
            image = Image.open(image_path)
            
            # Convert to RGB if needed
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize image if too small (OCR works better on larger images)
            width, height = image.size
            if width < 300 or height < 300:
                # Calculate new size maintaining aspect ratio
                scale_factor = max(300 / width, 300 / height)
                new_width = int(width * scale_factor)
                new_height = int(height * scale_factor)
                image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Enhance image for better OCR
            # Increase contrast
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(1.5)
            
            # Increase sharpness
            enhancer = ImageEnhance.Sharpness(image)
            image = enhancer.enhance(2.0)
            
            # Apply slight blur to smooth text
            image = image.filter(ImageFilter.UnsharpMask(radius=1, percent=150, threshold=3))
            
            return image
            
        except Exception as e:
            logging.error(f"Error preprocessing image: {str(e)}")
            # Return original image if preprocessing fails
            return Image.open(image_path)
    
    def extract_text(self, image_path):
        """
        Extract text from image using OCR
        """
        try:
            # Preprocess image
            processed_image = self.preprocess_image(image_path)
            
            # Extract text using Tesseract
            extracted_text = pytesseract.image_to_string(processed_image, config=self.ocr_config)
            
            # Clean extracted text
            cleaned_text = self.clean_extracted_text(extracted_text)
            
            logging.info(f"OCR extracted text: {cleaned_text}")
            return cleaned_text
            
        except Exception as e:
            logging.error(f"Error extracting text from image: {str(e)}")
            return ""
    
    def clean_extracted_text(self, text):
        """
        Clean and normalize extracted text
        """
        if not text:
            return ""
        
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text.strip())
        
        # Remove special characters that might interfere with medicine name detection
        text = re.sub(r'[^\w\s]', ' ', text)
        
        # Remove numbers that are standalone (likely dosage info)
        text = re.sub(r'\b\d+\b', '', text)
        
        # Remove very short words (likely OCR artifacts)
        words = text.split()
        words = [word for word in words if len(word) > 1]
        
        return ' '.join(words)
    
    def extract_text_with_confidence(self, image_path):
        """
        Extract text with confidence scores for each word
        """
        try:
            processed_image = self.preprocess_image(image_path)
            
            # Get detailed OCR data with confidence scores
            data = pytesseract.image_to_data(processed_image, output_type=pytesseract.Output.DICT)
            
            # Filter high-confidence text
            high_confidence_text = []
            for i, confidence in enumerate(data['conf']):
                if int(confidence) > 30:  # Only include text with >30% confidence
                    word = data['text'][i].strip()
                    if word and len(word) > 1:  # Filter out single characters and empty strings
                        high_confidence_text.append(word)
            
            return ' '.join(high_confidence_text)
            
        except Exception as e:
            logging.error(f"Error extracting text with confidence: {str(e)}")
            return self.extract_text(image_path)  # Fallback to basic extraction
    
    def detect_medicine_packaging(self, image_path):
        """
        Detect if image contains medicine packaging
        Returns confidence score and detected text areas
        """
        try:
            processed_image = self.preprocess_image(image_path)
            
            # Get bounding boxes for text detection
            data = pytesseract.image_to_data(processed_image, output_type=pytesseract.Output.DICT)
            
            # Analyze text patterns typical of medicine packaging
            medicine_indicators = [
                'tablet', 'capsule', 'mg', 'ml', 'syrup', 'strip', 
                'pharma', 'pharmaceutical', 'medicine', 'drug',
                'dose', 'dosage', 'expiry', 'mfg', 'batch'
            ]
            
            detected_indicators = 0
            total_words = 0
            
            for i, word in enumerate(data['text']):
                if word.strip() and int(data['conf'][i]) > 30:
                    total_words += 1
                    if any(indicator in word.lower() for indicator in medicine_indicators):
                        detected_indicators += 1
            
            # Calculate confidence based on medicine-related text
            confidence = (detected_indicators / max(total_words, 1)) * 100 if total_words > 0 else 0
            
            return {
                'is_medicine_packaging': confidence > 20,
                'confidence': confidence,
                'detected_indicators': detected_indicators,
                'total_words': total_words
            }
            
        except Exception as e:
            logging.error(f"Error detecting medicine packaging: {str(e)}")
            return {
                'is_medicine_packaging': True,  # Assume it is if detection fails
                'confidence': 50,
                'detected_indicators': 0,
                'total_words': 0
            }
