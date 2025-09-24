import cv2, os, json
from glob import glob
from PIL import Image

# ---------- IMAGE PREPROCESSING ----------
def scan_like_preprocess(image_path, save_path):
    img = cv2.imread(image_path)
    if img is None:   # skip unreadable files
        print(f"⚠️ Skipping (unreadable): {image_path}")
        return
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    denoised = cv2.fastNlMeansDenoising(gray, None, 30, 7, 21)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8,8))
    enhanced = clahe.apply(denoised)
    _, binary = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    if cv2.mean(binary)[0] < 127:  # ensure white background
        binary = cv2.bitwise_not(binary)
    cv2.imwrite(save_path, binary)

# ---------- CLEAN BAD EXTENSIONS ----------
def fix_extensions(folder):
    for fname in os.listdir(folder):
        if fname.endswith(".jppg"):
            old = os.path.join(folder, fname)
            new = os.path.join(folder, fname.replace(".jppg", ".jpg"))
            os.rename(old, new)
            print(f"🔄 Fixed extension: {fname} -> {os.path.basename(new)}")

# ---------- REMOVE CORRUPTED IMAGES ----------
def is_corrupted(image_path):
    try:
        # PIL check
        img = Image.open(image_path)
        img.verify()
        # OpenCV check
        img_cv = cv2.imread(image_path)
        if img_cv is None:
            return True
        return False
    except Exception:
        return True

def clean_split(split):
    folder = f"data/prescriptions/{split}"
    for fname in os.listdir(folder):
        if fname.lower().endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(folder, fname)
            if is_corrupted(path):
                print(f"❌ Removing corrupted: {path}")
                os.remove(path)

# ---------- PREPROCESS SPLIT ----------
def preprocess_split(split):
    in_dir = f"data/prescriptions/{split}"
    out_dir = f"data/preprocessed/{split}"
    os.makedirs(out_dir, exist_ok=True)
    for f in glob(os.path.join(in_dir, "*")):
        if not f.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        out_path = os.path.join(out_dir, os.path.basename(f))
        scan_like_preprocess(f, out_path)

# ---------- CLEAN ANNOTATIONS ----------
def clean_annotations():
    ann_file = "data/annotations/_annotations.coco.json"
    out_file = "data/annotations/_annotations_clean.coco.json"
    if not os.path.exists(ann_file):
        print("⚠️ No annotation file found. Skipping cleanup.")
        return

    with open(ann_file, "r") as f:
        coco = json.load(f)

    # Collect all valid files across train/valid/test
    valid_files = set()
    for split in ["train", "valid", "test"]:
        folder = f"data/prescriptions/{split}"
        if os.path.exists(folder):
            valid_files.update(os.listdir(folder))

    # Filter images
    new_images, valid_ids = [], set()
    for img in coco["images"]:
        if img["file_name"] in valid_files:
            new_images.append(img)
            valid_ids.add(img["id"])
        else:
            print(f"❌ Removing {img['file_name']} from annotations")

    # Filter annotations
    new_annotations = [ann for ann in coco["annotations"] if ann["image_id"] in valid_ids]

    # Save
    coco["images"] = new_images
    coco["annotations"] = new_annotations
    with open(out_file, "w") as f:
        json.dump(coco, f, indent=2)

    print(f"✅ Cleaned annotations saved to {out_file}")

# ---------- MAIN ----------
for split in ["train", "valid", "test"]:
    fix_extensions(f"data/prescriptions/{split}")
    clean_split(split)
    preprocess_split(split)

clean_annotations()

print("✅ Full preprocessing + cleaning done")
