from client import generate_content


def summarize_text(text):
    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    prompt = f"""
Summarize the following text into 2-3 concise sentences.

Text:
{text}
"""

    response = generate_content(prompt)

    try:
        summary = response["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError(
            "Unexpected response format from Gemini API."
        ) from exc

    return summary.strip()