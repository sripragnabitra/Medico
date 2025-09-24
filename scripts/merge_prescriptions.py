import os
import shutil
import random

def merge_prescriptions(src_paths, dst_root, train_ratio=0.8, val_ratio=0.1):
    # src_paths: list of folders containing images
    images = []
    for p in src_paths:
        for fname in os.listdir(p):
            if fname.lower().endswith((".jpg", ".png")):
                images.append(os.path.join(p, fname))

    random.shuffle(images)
    n = len(images)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    # train, val, test splits
    splits = {
        "train": images[:n_train],
        "valid": images[n_train:n_train+n_val],
        "test": images[n_train+n_val:]
    }
    for sp, files in splits.items():
        dst = os.path.join(dst_root, sp)
        os.makedirs(dst, exist_ok=True)
        for f in files:
            shutil.copy(f, os.path.join(dst, os.path.basename(f)))
    print("Merged into:", dst_root)

# Usage:
merge_prescriptions(
    src_paths=["data/kaggle_prescriptions/data", "My-First-Project-1/train", "My-First-Project-1/valid", "My-First-Project-1/test"],
    dst_root="data/prescriptions"
)
