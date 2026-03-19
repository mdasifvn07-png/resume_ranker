# resume_parser.py
import PyPDF2
import io
from pdfminer.high_level import extract_text_to_fp
from pdfminer.layout import LAParams
def extract_text_pypdf2(pdf_path):
    text = ""
    try:
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"[PyPDF2] Could not read {pdf_path}: {e}")
    return text.strip()
def extract_text_pdfminer(pdf_path):
    output = io.StringIO()
    try:
        with open(pdf_path, "rb") as f:
            extract_text_to_fp(f, output, laparams=LAParams())
        return output.getvalue().strip()
    except Exception as e:
        print(f"[pdfminer] Could not read {pdf_path}: {e}")
        return ""
def extract_resume_text(pdf_path):
    text = extract_text_pypdf2(pdf_path)
    if len(text) < 100:
        print(f"[Parser] Trying pdfminer...")
        text = extract_text_pdfminer(pdf_path)
    return text