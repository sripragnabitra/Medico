from fastapi import FastAPI, UploadFile, File
from ocr import extract_text
from model import categorize_text
from database import save_prescription, get_prescriptions
from schemas import PrescriptionResponse
from typing import List
import os
import shutil

app = FastAPI()

# Folder to temporarily store uploaded files
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploaded_prescriptions")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/ping")
def ping():
    test_data = {"medicine": "Paracetamol", "dose": "500mg", "instructions": "Take 1 tablet twice daily"}
    save_prescription("test_patient", test_data)
    return {"message": "✅ Ping successful, test prescription saved!"}


@app.post("/upload", response_model=PrescriptionResponse)
async def upload_prescription(patient_id: str, file: UploadFile = File(...)):
    # Save uploaded file to UPLOAD_DIR
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run OCR (extract_text) on the saved file
    text, preprocessed_image_path, text_file_path = extract_text(file_path)

    # Categorize extracted text
    categorized = categorize_text(text)

    # Save prescription to database
    save_prescription(patient_id, categorized)

    # Return categorized data along with paths for reference (optional)
    return {
        "patient_id": patient_id,
        "categorized": categorized,
        "preprocessed_image": preprocessed_image_path,
        "ocr_text_file": text_file_path
    }


@app.get("/history/{patient_id}", response_model=List[PrescriptionResponse])
async def get_history(patient_id: str):
    prescriptions = get_prescriptions(patient_id)
    return prescriptions
