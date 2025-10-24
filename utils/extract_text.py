import fitz  # PyMuPDF
import docx2txt
import os

def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    text = ""

    if ext == ".pdf":
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
    elif ext in [".docx", ".doc"]:
        text = docx2txt.process(file_path)
    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")
    
    return text.strip()
