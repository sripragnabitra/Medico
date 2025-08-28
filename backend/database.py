import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("medico-e7ebc-firebase-adminsdk-fbsvc-2a2b5efcbf.json")

# Initialize only once
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred, {
        "projectId": "medico-e7ebc"
    })

db = firestore.client()

def save_prescription(patient_id: str, data: dict):
    patient_ref = db.collection("patients").document(patient_id)
    patient_ref.collection("prescriptions").add(data)

def get_prescriptions(patient_id: str):
    patient_ref = db.collection("patients").document(patient_id)
    docs = patient_ref.collection("prescriptions").stream()

    results = []
    for d in docs:
        results.append(d.to_dict())
    return results