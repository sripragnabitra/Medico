from transformers import TrOCRProcessor, VisionEncoderDecoderModel
from PIL import Image
import torch, os

processor = TrOCRProcessor.from_pretrained("microsoft/trocr-large-handwritten")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-large-handwritten")

def run_trocr(img_path):
    image = Image.open(img_path).convert("RGB")
    pixel_values = processor(images=image, return_tensors="pt").pixel_values
    ids = model.generate(pixel_values, max_length=256, num_beams=5)
    return processor.batch_decode(ids, skip_special_tokens=True)[0]

if __name__ == "__main__":
    test_path = "data/preprocessed/test/14.jpg"   # change filename to one that exists
    print("Running TrOCR on:", test_path)
    print("Extracted text:", run_trocr(test_path))
