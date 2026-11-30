
from core.gemini_client import generate_response

response = generate_response(
    prompt="What is the Software Development Life Cycle? Explain in two sentences.",
    system_instruction=(
        "You are a senior software engineer "
        "who explains technical concepts clearly."
    )
)

print("Gemini Client Test:")
print(response)

