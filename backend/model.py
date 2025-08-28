def categorize_text(text: str) -> dict:
    # Dummy categorizer → later replace with BERT
    words = text.split()

    patient = "Unknown"
    doctor = "Unknown"
    diagnosis = []
    medicines = []

    for w in words:
        if "Dr." in w:
            doctor = w
        elif w.lower() in ["fever", "cough", "hypertension", "diabetes"]:
            diagnosis.append(w)
        elif any(c.isdigit() for c in w):  # crude medicine detection
            medicines.append(w)

    return {
        "patient": patient,
        "doctor": doctor,
        "diagnosis": diagnosis,
        "medicines": medicines
    }
