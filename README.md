Prescription Management System

A full-stack application to extract patient details, doctor details, illnesses, treatments, and medicines from prescription images, and store them in a database for each patient.

Built with:

Backend: FastAPI, Tesseract OCR, BERT, Firebase

Frontend: Flutter

🚀 Features

Upload prescription images via mobile app.

OCR extraction of text using Tesseract.

BERT-based classification of extracted tokens:

👨‍⚕️ Doctor details

🧑‍🦱 Patient details

💊 Medicines

🤒 Illnesses

📝 Treatment instructions

Unique patient ID → aggregates full medical history.

Patients can login and view all past prescriptions in the app.

🛠️ Project Structure
backend/
  app.py              # FastAPI main app
  database.py         # Firebase integration
  model.py            # BERT model for classification
  ocr.py              # OCR extraction logic
  schemas.py          # Pydantic schemas
  requirements.txt    # Python dependencies
  serviceAccountKey.json  # Firebase credentials

frontend/
  lib/
    screens/          # Login, Upload, History screens
    services/         # API integration
    widgets/          # Reusable UI components
    main.dart         # Flutter entry point
  pubspec.yaml        # Flutter dependencies

⚡ Setup Instructions
1. Clone the Repository
git clone https://github.com/<your-username>/<your-repo>.git
cd backend

2. Setup Virtual Environment
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate  # Linux/Mac

3. Install Python Dependencies
pip install -r requirements.txt

4. Install Tesseract OCR

⚠️ Required separately (not installed via pip).

Windows:
Download & install from UB Mannheim Tesseract Builds
.
Default path:

C:\Program Files\Tesseract-OCR\tesseract.exe


Linux (Debian/Ubuntu):

sudo apt-get update
sudo apt-get install tesseract-ocr libtesseract-dev


MacOS (Homebrew):

brew install tesseract

5. Configure Tesseract Path

If Tesseract is not in your system PATH, add this line to ocr.py:

import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

6. Run the Backend
uvicorn app:app --reload


Open API docs: http://127.0.0.1:8000/docs

7. Setup Frontend (Flutter)
cd frontend
flutter pub get
flutter run

✅ TODOs

 Annotate sample prescriptions for BERT training.

 Train/fine-tune classification model.

 Improve OCR preprocessing with OpenCV.

 Dockerize backend for easy deployment (future).

📖 License

MIT License