
from agents.developer_agent import DeveloperAgent


requirements = """
Build a simple calculator application.

Functional Requirements:
- FR1: The application must accept two numbers.
- FR2: The application must support addition.
- FR3: The application must support subtraction.
- FR4: The application must display the result.
"""

design = """
Architecture:
- Build a simple Python command-line application.
- Use a separate calculator module for arithmetic operations.
- Use main.py as the application entry point.
- Keep the implementation simple and modular.
"""


developer = DeveloperAgent()

result = developer.develop(
    requirements=requirements,
    design=design
)

print("\n========== IMPLEMENTATION SUMMARY ==========")
print(result["summary"])

print("\n========== GENERATED FILES ==========")

for file in result["files"]:
    print("\nFile:", file["path"])
    print("Content:")
    print(file["content"])
