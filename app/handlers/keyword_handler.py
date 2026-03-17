def extract_keyword(field, text):
    keyword = field.get("keyword", "").lower()
    direction = field.get("direction", "after")
    window = field.get("window", 1)
    multiple = field.get("multiple", False)

    if not keyword:
        return None

    lines = text.split("\n")
    results = []

    for i, line in enumerate(lines):
        if keyword in line.lower():

            if direction == "after":
                chunk = lines[i + 1:i + 1 + window]

            elif direction == "before":
                chunk = lines[max(0, i - window):i]

            else:
                chunk = []

            value = " ".join(chunk).strip()

            if value:
                if multiple:
                    results.append(value)
                else:
                    return value

    return results if multiple and results else None