import re


def extract_regex(field, text):
    pattern = field.get("pattern")
    multiple = field.get("multiple", False)

    if not pattern:
        return None

    try:
        matches = re.findall(pattern, text)

        if not matches:
            return None

        # Return multiple or single
        if multiple:
            return matches
        else:
            return matches[0]

    except Exception:
        return None
