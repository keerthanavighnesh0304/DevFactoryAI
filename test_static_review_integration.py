from pathlib import Path

from orchestrator.workflow import SoftwareFactoryOrchestrator


# Create the orchestrator
factory = SoftwareFactoryOrchestrator()


# Sample project requirements
requirements = """
Project: Simple Calculator

Functional Requirements:
FR1: The calculator must support addition.
FR2: The calculator must support subtraction.
FR3: The calculator must accept numeric inputs.
FR4: The calculator must display the result.
"""


# Sample software design
design = """
Architecture:
A simple Python command-line calculator.

Components:
1. calculator.py - Contains arithmetic functions.
2. main.py - Accepts user input and displays results.

The calculator should support addition and subtraction.
"""


# Sample implementation with a deliberate issue:
# The subtraction function exists, but main.py never uses it.
implementation = {
    "summary": "A simple command-line calculator.",
    "files": [
        {
            "path": "calculator.py",
            "content": '''
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
'''
        },
        {
            "path": "main.py",
            "content": '''
from calculator import add

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

result = add(a, b)

print("Result:", result)
'''
        }
    ]
}


# Prepare project state as if the earlier agents
# have already completed their work.
factory.project_state = {
    "project_id": "static_review_test",
    "software_idea": "Simple Calculator",
    "requirements": requirements,
    "design": design,
    "implementation": implementation,
    "output_directory": str(
        Path("generated_projects") / "StaticReviewIntegrationTest"
    ),
    "created_files": [],
    "testing_report": None,
    "testing_status": "not_started",
    "status": "awaiting_approval"
}


# Stage 1: Save generated files with approval
print("\n========== SAVING SAMPLE PROJECT ==========")

saved_state = factory.save_project(approved=True)

print("\nProject status:", saved_state["status"])


# Stage 2: Run static code review
print("\n========== RUNNING STATIC REVIEW ==========")

reviewed_state = factory.run_static_review()

report = reviewed_state["testing_report"]

print("\n========== STATIC REVIEW REPORT ==========")

print("\nSummary:")
print(report["summary"])

print("\nTest Cases:")
for case in report["test_cases"]:
    print(f'{case["id"]}: {case["description"]}')
    print("Expected:", case["expected_result"])

print("\nPotential Findings:")
for finding in report["findings"]:
    print(f'{finding["id"]} [{finding["severity"]}]')
    print(finding["description"])
    print("Recommendation:", finding["recommendation"])

print("\nUnverified Requirements:")
for item in report["unverified_requirements"]:
    print("-", item)

print("\n========== FINAL STATUS ==========")
print("Project:", reviewed_state["status"])
print("Testing:", reviewed_state["testing_status"])