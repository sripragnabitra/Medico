import json, os, cv2
from PIL import Image

# Paths
ann_file = "data/annotations/_annotations_clean.coco.json"
img_root = "data/preprocessed/train"
out_dir = "data/trocr_dataset"
os.makedirs(out_dir, exist_ok=True)

# Load annotations
with open(ann_file, "r") as f:
    coco = json.load(f)

# Index images
img_map = {img["id"]: img for img in coco["images"]}

pairs = []
for ann in coco["annotations"]:
    img_info = img_map[ann["image_id"]]
    file_name = img_info["file_name"]
    img_path = os.path.join(img_root, file_name)

    if not os.path.exists(img_path):
        continue

    # Crop using bbox
    x, y, w, h = map(int, ann["bbox"])
    image = cv2.imread(img_path)
    crop = image[y:y+h, x:x+w]

    # Save crop
    crop_name = f"{file_name.split('.')[0]}_{ann['id']}.png"
    crop_path = os.path.join(out_dir, crop_name)
    cv2.imwrite(crop_path, crop)

    # Store (image_path, text)
    if "text" in ann:
        pairs.append({"image": crop_path, "label": ann["text"]})

# Save as JSON lines (TrOCR fine-tuning format)
with open("data/trocr_dataset/dataset.jsonl", "w", encoding="utf-8") as f:
    for p in pairs:
        f.write(json.dumps(p, ensure_ascii=False) + "\n")

print(f"✅ Created {len(pairs)} crop-text pairs for TrOCR fine-tuning")
