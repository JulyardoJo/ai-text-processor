import os

from dotenv import load_dotenv


load_dotenv()


AI_API_KEY = os.getenv("AI_API_KEY")
AI_API_URL = os.getenv("AI_API_URL")
AI_MODEL = os.getenv("AI_MODEL")


if not AI_API_KEY:
    raise ValueError("AI_API_KEY is not configured.")

if not AI_API_URL:
    raise ValueError("AI_API_URL is not configured.")

if not AI_MODEL:
    raise ValueError("AI_MODEL is not configured.")