
import pytesseract
from PIL import Image

# Tesseract installation path (Windows)
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_image(file_path):
    try:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return text

    except Exception as e:
        print("Error extracting image:", e)
        return None
