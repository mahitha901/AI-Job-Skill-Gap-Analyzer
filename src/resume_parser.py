
import fitz

def extract_resume_text(pdf_file):

    document = fitz.open(stream=pdf_file.read(), filetype="pdf")

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text
