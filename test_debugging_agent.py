
import json
import pytest

from agents.debugging_agent import DebuggingAgent


requirements = """
FR1: The calculator must support addition.
FR2: The calculator must support subtraction.
FR3: The calculator must accept two numeric inputs.
FR4: The calculator must display the calculated result.
"""

implementation = {
    "files": [
        {
            "path": "calculator.py",
            "content": "def add(a, b):\n    return a + b"
        },
        {
            "path": "main.py",
            "content": "from calculator import add"
        }
    ],
    "summary": "Simple calculator implementation."
}

testing_report = {
    "findings": [
        {
            "id": "F1",
            "category": "Functional",
            "severity": "High",
            "file_path": "main.py",
            "description": "Subtraction is not implemented.",
            "evidence": "No subtraction function is called."
        }
    ]
}


def create_valid_debugging_response():
    return json.dumps({
        "summary": "Identified and proposed a fix for the missing subtraction functionality.",
        "fixes": [
            {
                "finding_ids": ["F1"],
                "file_path": "main.py",
                "issue": "Subtraction functionality is missing.",
                "explanation": "Added subtraction support.",
                "corrected_content": (
                    "from calculator import add, subtract\n"
                    "print(subtract(10, 5))"
                )
            }
        ]
    })


def test_debugging_agent_handles_no_findings():

    agent = DebuggingAgent()

    report_without_findings = {"findings": []}

    result = agent.debug_implementation(
        requirements=requirements,
        implementation=implementation,
        testing_report=report_without_findings
    )

    assert result["fixes"] == []
    assert "No issues" in result["summary"]


def test_debugging_agent_generates_valid_fixes(monkeypatch):

    agent = DebuggingAgent()

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: create_valid_debugging_response()
    )

    result = agent.debug_implementation(
        requirements=requirements,
        implementation=implementation,
        testing_report=testing_report
    )

    assert len(result["fixes"]) == 1

    fix = result["fixes"][0]

    assert fix["finding_ids"] == ["F1"]
    assert fix["file_path"] == "main.py"
    assert fix["corrected_content"] != ""


def test_debugging_agent_rejects_invalid_finding_id(monkeypatch):

    agent = DebuggingAgent()

    response = {
        "summary": "Proposed a fix.",
        "fixes": [
            {
                "finding_ids": ["F99"],
                "file_path": "main.py",
                "issue": "Missing functionality.",
                "explanation": "Add the missing function.",
                "corrected_content": "print('fixed')"
            }
        ]
    }

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(response)
    )

    with pytest.raises(ValueError):
        agent.debug_implementation(
            requirements=requirements,
            implementation=implementation,
            testing_report=testing_report
        )


def test_debugging_agent_rejects_unknown_file_path(monkeypatch):

    agent = DebuggingAgent()

    response = {
        "summary": "Proposed a fix.",
        "fixes": [
            {
                "finding_ids": ["F1"],
                "file_path": "unknown.py",
                "issue": "Missing functionality.",
                "explanation": "Add the missing function.",
                "corrected_content": "print('fixed')"
            }
        ]
    }

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(response)
    )

    with pytest.raises(ValueError):
        agent.debug_implementation(
            requirements=requirements,
            implementation=implementation,
            testing_report=testing_report
        )


def test_debugging_agent_rejects_duplicate_file_fixes(monkeypatch):

    agent = DebuggingAgent()

    response = {
        "summary": "Proposed duplicate fixes.",
        "fixes": [
            {
                "finding_ids": ["F1"],
                "file_path": "main.py",
                "issue": "Issue one.",
                "explanation": "First fix.",
                "corrected_content": "print('first fix')"
            },
            {
                "finding_ids": ["F1"],
                "file_path": "main.py",
                "issue": "Issue two.",
                "explanation": "Second fix.",
                "corrected_content": "print('second fix')"
            }
        ]
    }

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(response)
    )

    with pytest.raises(ValueError):
        agent.debug_implementation(
            requirements=requirements,
            implementation=implementation,
            testing_report=testing_report
        )
