import re


def clean_text(text: str) -> str:
    if not text:
        return ""

    # Normalize line breaks
    text = re.sub(r'\r\n', '\n', text)

    # Remove excessive newlines
    text = re.sub(r'\n+', '\n', text)

    # Replace multiple spaces with single space
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove weird unicode artifacts (optional basic cleanup)
    text = text.replace("\xa0", " ")

    # Strip leading/trailing whitespace
    text = text.strip()

    return text
