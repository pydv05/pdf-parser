import spacy

try:
    nlp = spacy.load("en_core_web_sm")
except:
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")
def extract_entity(field, text):
    label = field.get("label")
    multiple = field.get("multiple", False)

    if not label:
        return None

    try:
        # Limit text for performance
        doc = nlp(text[:5000])

        results = [ent.text for ent in doc.ents if ent.label_ == label]

        if not results:
            return None

        return results if multiple else results[0]

    except Exception:
        return None