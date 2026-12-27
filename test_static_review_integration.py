
from orchestrator.workflow import SoftwareFactoryOrchestrator


def test_static_review_integration(tmp_path, monkeypatch):

    factory = SoftwareFactoryOrchestrator()

    requirements = """
    Project: Simple Calculator

    Functional Requirements:
    FR1: Support addition.
    FR2: Support subtraction.
    FR3: Accept numeric inputs.
    FR4: Display the result.
    """

    design = """
    Architecture:
    A Python command-line calculator.

    Components:
    1. calculator.py - Contains arithmetic functions.
    2. main.py - Accepts user input and displays results.
    """

    implementation = {
        "summary": "A simple command-line calculator.",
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
from calculator import add

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

result = add(a, b)
print("Result:", result)
"""
            }
        ]
    }

    # Prepare the project state
    factory.project_state = {
        "project_id": "static_review_test",
        "software_idea": "Simple Calculator",
        "requirements": requirements,
        "design": design,
        "implementation": implementation,
        "output_directory": str(tmp_path / "StaticReviewIntegrationTest"),
        "created_files": [],
        "testing_report": None,
        "testing_history": [],
        "testing_status": "not_started",
        "debugging_report": None,
        "debugging_status": "not_started",
        "fix_status": "not_started",
        "status": "awaiting_approval"
    }

    # Save the generated project
    saved_state = factory.save_project(approved=True)

    assert saved_state["status"] == "saved"
    assert len(saved_state["created_files"]) == 2

    # Mock the Testing Agent response
    mock_report = {
        "summary": "Static review completed successfully.",
        "test_cases": [
            {
                "id": "TC1",
                "requirement_id": "FR1",
                "description": "Check addition functionality.",
                "type": "Functional",
                "expected_result": "Two numbers should be added."
            }
        ],
        "findings": [],
        "unverified_requirements": [
            "Runtime behaviour has not been verified."
        ]
    }

    monkeypatch.setattr(
        factory.testing_agent,
        "test_implementation",
        lambda requirements, design, implementation: mock_report
    )

    # Run static review
    reviewed_state = factory.run_static_review()

    # Verify testing results
    assert reviewed_state["testing_status"] == "completed"
    assert reviewed_state["testing_report"] == mock_report
    assert reviewed_state["status"] == "saved"

    # Verify generated files still exist
    assert (
        tmp_path / "StaticReviewIntegrationTest" / "calculator.py"
    ).is_file()

    assert (
        tmp_path / "StaticReviewIntegrationTest" / "main.py"
    ).is_file()
