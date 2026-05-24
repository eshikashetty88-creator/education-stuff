import PyPDF2

def load_document(file):

    if file.type == "application/pdf":
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""

        for page in pdf_reader.pages:
            text += page.extract_text() or ""

        return text

    else:
        return file.read().decode("utf-8", errors="ignore")