import fitz  # PyMuPDF


def extract_text_from_pdf(file_path: str) -> str:
    text = ""

    try:
        with fitz.open(file_path) as doc:
            for page in doc:
                try:
                    page_text = page.get_text()
                    if page_text:
                        text += page_text + "\n"
                except Exception as e:
                    print(f"Error reading page: {e}")

    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

    return text.strip()