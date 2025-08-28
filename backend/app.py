from fastapi import FastAPI, UploadFile, File
from ocr import extract_text
from model import categorize_text
from database import save_prescription, get_prescriptions
from schemas import PrescriptionResponse
from typing import List

app = FastAPI()

@app.get("/ping")
def ping():
    test_data = {"medicine": "Paracetamol", "dose": "500mg", "instructions": "Take 1 tablet twice daily"}
    save_prescription("test_patient", test_data)
    return {"message": "✅ Ping successful, test prescription saved!"}

@app.post("/upload", response_model=PrescriptionResponse)
async def upload_prescription(patient_id: str, file: UploadFile = File(...)):
    image_bytes = await file.read()
    text = extract_text(image_bytes)
    categorized = categorize_text(text)

    save_prescription(patient_id, categorized)

    return categorized


@app.get("/history/{patient_id}", response_model=List[PrescriptionResponse])
async def get_history(patient_id: str):
    prescriptions = get_prescriptions(patient_id)
    return prescriptions
