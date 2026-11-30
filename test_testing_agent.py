
from agents.testing_agent import TestingAgent


requirements = """
FR1: The calculator must support addition.
FR2: The calculator must support subtraction.
FR3: The calculator must accept two numeric inputs.
FR4: The calculator must display the calculated result.
"""

design = """
Build a Python command-line calculator.

Use:
- calculator.py for arithmetic functions.
- main.py for user interaction.

Keep the implementation modular.
"""

implementation = {
    "files": [
        {
            "path": "calculator.py",
            "content": """
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
"""
        },
        {
            "path": "main.py",
            "content": """
from calculator import add, subtract

def main():
    num1 = float(input("First number: "))
    num2 = float(input("Second number: "))

    print(add(num1, num2))
"""
        }
    ],
    "summary": "Simple calculator implementation."
}


testing_agent = TestingAgent()

report = testing_agent.test_implementation(
    requirements=requirements,
    design=design,
    implementation=implementation
)


print("\n========== TESTING SUMMARY ==========")
print(report["summary"])

print("\n========== TEST CASES ==========")

for case in report["test_cases"]:
    print(f"\n{case['id']} - {case['description']}")
    print("Requirement:", case["requirement_id"])
    print("Type:", case["type"])
    print("Expected:", case["expected_result"])

print("\n========== FINDINGS ==========")

for finding in report["findings"]:
    print(f"\n{finding['id']} - {finding['severity']}")
    print("Category:", finding["category"])
    print("File:", finding["file_path"])
    print("Description:", finding["description"])
    print("Evidence:", finding["evidence"])
    print("Recommendation:", finding["recommendation"])

print("\n========== UNVERIFIED REQUIREMENTS ==========")

for item in report["unverified_requirements"]:
    print("-", item)
