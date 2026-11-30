
from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent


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


if __name__ == "__main__":
    main()
"""
        }
    ],
    "summary": "Simple calculator implementation."
}


# Step 1: Run the Testing Agent
print("\nRunning Testing Agent...")

testing_agent = TestingAgent()

testing_report = testing_agent.test_implementation(
    requirements=requirements,
    design=design,
    implementation=implementation
)

print("\nTesting Summary:")
print(testing_report["summary"])


# Step 2: Run the Debugging Agent
print("\nRunning Debugging Agent...")

debugging_agent = DebuggingAgent()

debugging_report = debugging_agent.debug_implementation(
    requirements=requirements,
    implementation=implementation,
    testing_report=testing_report
)


# Step 3: Display proposed fixes
print("\n========== DEBUGGING SUMMARY ==========")
print(debugging_report["summary"])

print("\n========== PROPOSED FIXES ==========")

for fix in debugging_report["fixes"]:
    print("\nFinding IDs:", ", ".join(fix["finding_ids"]))
    print("File:", fix["file_path"])
    print("Issue:", fix["issue"])
    print("Explanation:", fix["explanation"])

    print("\nCorrected Code:")
    print(fix["corrected_content"])

print("\nDebugging analysis completed.")
