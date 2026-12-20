import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read the API key
api_key = os.getenv("GEMINI_API_KEY")

# Check whether it exists without printing it
if api_key:
    print("Gemini API key loaded successfully!")
else:
    print("Gemini API key not found. Check your .env file.")