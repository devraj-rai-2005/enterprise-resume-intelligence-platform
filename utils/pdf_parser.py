import fitz


def extract_pdf(path: str):

    document = fitz.open(path)

    text = ""

    for page in document:
        text += page.get_text()

    return text