import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


def extract_ai(field, text):
    prompt = field.get("prompt")
    multiple = field.get("multiple", False)

    if not prompt:
        return None

    if not client:
        print("OpenAI client not configured")
        return None

    try:
        truncated_text = text[:4000]

        full_prompt = f"""
Extract the following:

{prompt}

Return ONLY the result.
If multiple values, return as a JSON array.

TEXT:
{truncated_text}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": full_prompt}],
            temperature=0
        )

        result = response.choices[0].message.content.strip()

        if multiple:
            try:
                import json
                return json.loads(result)
            except:
                return [item.strip() for item in result.split(",")]

        return result

    except Exception as e:
        print(f"AI extraction error: {e}")
        return None