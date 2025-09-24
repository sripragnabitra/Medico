# scripts/download_dataset.py

import os
from dotenv import load_dotenv
from roboflow import Roboflow
import kagglehub

# --- Roboflow dataset ---
load_dotenv(dotenv_path=os.path.join("backend", ".env"))

rf = Roboflow(api_key=os.getenv("ROBOFLOW_API_KEY"))
project = rf.workspace("medico").project("my-first-project-nz47n")
dataset_rf = project.version(1).download("coco")
print("✅ Roboflow dataset downloaded to:", dataset_rf.location)

# --- Kaggle dataset ---
path_kaggle = kagglehub.dataset_download("mehaksingal/illegible-medical-prescription-images-dataset")
print("✅ Kaggle dataset downloaded to:", path_kaggle)
