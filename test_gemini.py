
from google import genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Send a simple request
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an AI agent is in two sentences."
)

print("Gemini response:")
print(response.text)

