Prescription Management System

A full-stack application to scan, preprocess, and extract structured data from medical prescriptions, storing each patient’s medical history securely.

⚙️ Tech Stack

Backend

FastAPI (Python)

OCR: TrOCR (Microsoft Transformer OCR)

OpenCV (scanner-like preprocessing)

Firebase Firestore (cloud database)

Frontend

Flutter (mobile app for patients & doctors)

Dataset

Roboflow (prescription dataset)

Kaggle (handwritten medical prescriptions)

Medicine dictionary (drug name correction)

🚀 Features

📤 Upload prescription images via Flutter mobile app.

🔍 Preprocessing pipeline → converts photos into clean “scanner-like” images.

🧠 OCR with TrOCR → extracts text (doctor, patient, medicines, doses, illnesses, instructions).

📊 Post-processing with medicine dictionary → corrects OCR spelling errors (e.g. Paracitamol → Paracetamol).

🗂️ BERT-based classification (future) → auto-tag extracted tokens into categories:

👨‍⚕️ Doctor details

🧑‍🦱 Patient details

💊 Medicines

🤒 Illnesses

📝 Treatment instructions

🆔 Unique patient ID → aggregates all prescriptions into one medical history.

📱 Patients can log in and view history on mobile app.

📂 Project Structure
medico/
│
├── backend/
│   ├── app.py                 # FastAPI entrypoint
│   ├── ocr.py                 # OCR pipeline (TrOCR + preprocessing)
│   ├── model.py               # Classification (BERT / rule-based)
│   ├── database.py            # Firebase Firestore integration
│   ├── schemas.py             # Pydantic schemas
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Secrets (Roboflow, Firebase)
│
├── data/
│   ├── prescriptions/         # Clean merged dataset (train/valid/test)
│   ├── preprocessed/          # Scanner-like preprocessed images
│   └── annotations/           # COCO/JSON annotations
│
├── scripts/
│   ├── download_dataset.py    # Fetch Roboflow + Kaggle datasets
│   ├── preprocess_dataset.py  # Clean + preprocess + fix annotations
│   └── ...
│
├── frontend/
│   ├── lib/                   # Flutter code
│   │   ├── screens/           # Upload, History, Login
│   │   ├── services/          # API integration
│   │   └── widgets/           # Reusable UI
│   ├── pubspec.yaml           # Flutter dependencies
│   └── main.dart              # Entry point
│
└── README.md

🛠️ Setup Instructions
1. Clone the Repository
git clone https://github.com/<your-username>/<your-repo>.git
cd medico/backend

2. Setup Virtual Environment
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate  # Linux/Mac

3. Install Python and OCR Dependencies

This project uses TrOCR (Transformer-based OCR) from Hugging Face.
pip install -r requirements.txt

4. Environment Variables

Add secrets in backend/.env:

ROBOFLOW_API_KEY=xxxx
FIREBASE_CREDENTIALS=serviceAccountKey.json

5. Run Backend
uvicorn app:app --reload

Open API docs → http://127.0.0.1:8000/docs

7. Setup Frontend (Flutter)
cd ../frontend
flutter pub get
flutter run

✅ TODOs

 Fine-tune TrOCR on prescription dataset.

 Train BERT classifier for token categorization.

 Expand drug dictionary (integrate with OpenFDA / Indian Medicine DB).

 Connect Firebase Auth for secure patient login.

 Dockerize backend for deployment.

📖 License

MIT License