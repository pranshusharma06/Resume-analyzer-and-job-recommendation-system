from extraction.docx_extract import extract_docx

file_path = "test_resumes/ajay_resume.docx"

text = extract_docx(file_path)

print(text)