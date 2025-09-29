# MediScan 🩺💊

MediScan is an AI-powered medicine recognition system built with **Flask**, **OCR (Tesseract)**, and **Fuzzy Matching**.  
It allows users to:
- Upload a medicine image → Extracts text using OCR
- Search for medicine details by name
- Get detailed medicine info from a predefined database

## 🚀 Features
- Flask-based web app
- OCR text extraction (Pytesseract + Pillow)
- Fuzzy medicine name matching
- Clean error handling and flash messages
- Simple UI with `index.html` and `results.html`

## 📂 Project Structure
- `app.py` → Flask application
- `medicine_db.py` → Medicine database
- `ocr_processor.py` → OCR helper class
- `templates/` → HTML pages
- `uploads/` → Temporary uploaded images (auto-deleted after processing)

## 🔧 Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/mediscan.git
   cd mediscan
