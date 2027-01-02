import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")

if not API_KEY or not MODEL_NAME:
    raise ValueError(
        "Set GEMINI_API_KEY and GEMINI_MODEL in your .env file."
    )

# Timeout is in milliseconds
client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(timeout=60_000)
)


def generate_response(prompt):

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

    except Exception as e:
        raise RuntimeError(f"Gemini request failed: {e}") from e

    if not response.text:
        raise RuntimeError(
            "Gemini returned an empty answer. Please try again."
        )

    return response.text