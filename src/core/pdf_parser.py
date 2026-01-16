from PyPDF2 import PdfReader
from configs.settings import MAX_TEXT_LENGTH

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    
    # Limit extraction to avoid processing huge PDFs
    for idx, page in enumerate(reader.pages):
        if len(text) > MAX_TEXT_LENGTH:
            break
        text += page.extract_text()
    
    return text[:MAX_TEXT_LENGTH]