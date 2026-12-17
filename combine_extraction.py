
from pathlib import Path

from extraction.pdf_extract import extract_pdf
from extraction.docx_extract import extract_docx

from extraction.txt_extract import extract_txt
from extraction.image_extract import extract_image


def extract_resume(file_path):

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    

    elif extension == ".txt":
        return extract_txt(file_path)

    elif extension in [".jpg", ".jpeg", ".png"]:
        return extract_image(file_path)

    else:
        raise ValueError("Unsupported file format")
