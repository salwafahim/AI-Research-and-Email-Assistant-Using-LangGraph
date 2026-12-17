import os

from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

if not GOOGLE_API_KEY or not GEMINI_MODEL:
    raise ValueError("Set GOOGLE_API_KEY and GEMINI_MODEL in the .env file.")