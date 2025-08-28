import cv2
import pytesseract
from PIL import Image

# (Only if on Windows: set the tesseract.exe path manually)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
image = cv2.imread("sample_prescriptions/sample1.jpg")

# Preprocessing (improves accuracy)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
gray = cv2.medianBlur(gray, 3)

# Save temp processed image
cv2.imwrite("temp.png", gray)

# Run OCR
text = pytesseract.image_to_string(Image.open("temp.png"))

print("Extracted Text:")
print(text)
