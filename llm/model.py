
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API configuration
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


# Generate response
def generate_response(prompt):

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
