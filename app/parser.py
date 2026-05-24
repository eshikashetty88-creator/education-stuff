import pypdf

def extract_text_from_pdf(file):
    text = ""

    with pypdf.PdfReader(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text


def extract_text(file):
    # Detect file type
    if file.name.endswith(".pdf"):
        return extract_text_from_pdf(file)

    elif file.name.endswith(".txt"):
        return file.read().decode("utf-8")

    elif file.name.endswith(".docx"):
        from docx import Document
        doc = Document(file)
        return "\n".join([p.text for p in doc.paragraphs])

    else:
        return ""