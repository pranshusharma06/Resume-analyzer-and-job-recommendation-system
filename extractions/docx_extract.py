
from docx import Document

def extract_docx(file_path):

    # Open the DOCX file
    document = Document(file_path)

    text = ""

    # Extract text from paragraphs
    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    # Extract text from tables
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                text += cell.text + " "
            text += "\n"

    return text
