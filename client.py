import time

import requests

from config import AI_API_KEY, AI_API_URL


MAX_ATTEMPTS = 3
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


def generate_content(text):
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": AI_API_KEY,
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": text
                    }
                ]
            }
        ]
    }

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            response = requests.post(
                AI_API_URL,
                headers=headers,
                json=payload,
                timeout=30,
            )

            response.raise_for_status()
            break

        except requests.HTTPError as exc:
            status_code = exc.response.status_code

            if (
                status_code not in RETRYABLE_STATUS_CODES
                or attempt == MAX_ATTEMPTS
            ):
                raise RuntimeError(
                    f"Gemini API request failed with status {status_code}."
                ) from exc

            time.sleep(2)

        except requests.RequestException as exc:
            if attempt == MAX_ATTEMPTS:
                raise RuntimeError(
                    "Failed to communicate with Gemini API."
                ) from exc

            time.sleep(2)

    return response.json()