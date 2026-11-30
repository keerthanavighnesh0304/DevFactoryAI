
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables from .env
load_dotenv()

# Model configuration
MODEL_ID = "gemini-3.5-flash-lite"

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY not found. Check your .env file."
    )


# Initialize one shared Gemini client
_client = genai.Client(api_key=API_KEY)


def generate_response(
    prompt: str,
    system_instruction: str = "You are a helpful AI assistant.",
    temperature: float = 0.2,
    response_mime_type: str = "text/plain"
) -> str:
    """
    Send a prompt to Gemini and return its text response.
    Supports both plain text and structured JSON output.
    """

    response = _client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=temperature,
            response_mime_type=response_mime_type
        )
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text