from .utils.pdf import extract_text_from_pdf
from .utils.cleaner import clean_text

from .handlers.regex_handler import extract_regex
from .handlers.keyword_handler import extract_keyword
from .handlers.entity_handler import extract_entity
from .handlers.ai_handler import extract_ai


def extract_field(field, text):
    field_type = field.get("type")

    try:
        if field_type == "regex":
            return extract_regex(field, text)

        elif field_type == "keyword":
            return extract_keyword(field, text)

        elif field_type == "entity":
            return extract_entity(field, text)

        elif field_type == "ai":
            return extract_ai(field, text)

        else:
            print(f"Unknown field type: {field_type}")
            return None

    except Exception as e:
        print(f"Error extracting field '{field.get('name')}': {e}")
        return None


def run_extraction(file_path, schema):
    # Step 1: Extract text
    raw_text = extract_text_from_pdf(file_path)

    if not raw_text:
        print("No text extracted from PDF")
        return {}

    # Step 2: Clean text
    text = clean_text(raw_text)

    results = {}

    # Step 3: Loop through schema fields
    for field in schema.get("fields", []):
        field_name = field.get("name")

        if not field_name:
            print("Skipping field with missing name")
            continue

        value = extract_field(field, text)

        # Step 4: Fallback logic
        if not value and field.get("fallback"):
            for fallback in field["fallback"]:
                value = extract_field(fallback, text)
                if value:
                    break

        results[field_name] = value

    return results