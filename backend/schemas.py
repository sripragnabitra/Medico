from pydantic import BaseModel
from typing import List, Optional

class PrescriptionResponse(BaseModel):
    patient: str
    doctor: str
    diagnosis: List[str]
    medicines: List[str]
