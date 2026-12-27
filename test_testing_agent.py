
import json
import pytest

from agents.testing_agent import TestingAgent


requirements = """
FR1: The calculator must support addition.
FR2: The calculator must support subtraction.
FR3: The calculator must accept two numeric inputs.
FR4: The calculator must display the calculated result.
"""

design = """
Build a Python command-line calculator.

Use calculator.py for arithmetic functions.
Use main.py for user interaction.
Keep the implementation modular.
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


def create_valid_testing_report():
    return {
        "summary": "The implementation has been reviewed.",
        "test_cases": [
            {
                "id": "TC1",
                "requirement_id": "FR1",
                "description": "Verify addition of two numbers.",
                "type": "Functional",
                "expected_result": "The correct sum should be displayed."
            }
        ],
        "findings": [
            {
                "id": "F1",
                "category": "Design Compliance",
                "severity": "Medium",
                "file_path": "main.py",
                "description": "The implementation does not handle subtraction.",
                "evidence": "No subtraction operation is present.",
                "recommendation": "Implement subtraction functionality."
            }
        ],
        "unverified_requirements": ["FR4"]
    }


def test_testing_agent_generates_valid_report(monkeypatch):

    agent = TestingAgent()

    report = create_valid_testing_report()

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(report)
    )

    result = agent.test_implementation(
        requirements=requirements,
        design=design,
        implementation=implementation
    )

    assert result["summary"] == report["summary"]
    assert len(result["test_cases"]) == 1
    assert len(result["findings"]) == 1
    assert result["findings"][0]["id"] == "F1"
    assert result["findings"][0]["category"] == "Design Compliance"
    assert result["findings"][0]["severity"] == "Medium"
    assert result["unverified_requirements"] == ["FR4"]


def test_testing_agent_rejects_empty_requirements():

    agent = TestingAgent()

    with pytest.raises(ValueError):
        agent.test_implementation(
            requirements="",
            design=design,
            implementation=implementation
        )


def test_testing_agent_rejects_empty_design():

    agent = TestingAgent()

    with pytest.raises(ValueError):
        agent.test_implementation(
            requirements=requirements,
            design="",
            implementation=implementation
        )


def test_testing_agent_rejects_invalid_json(monkeypatch):

    agent = TestingAgent()

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: "This is not valid JSON"
    )

    with pytest.raises(ValueError):
        agent.test_implementation(
            requirements=requirements,
            design=design,
            implementation=implementation
        )


def test_testing_agent_rejects_invalid_finding_category(monkeypatch):

    agent = TestingAgent()

    report = create_valid_testing_report()
    report["findings"][0]["category"] = "Unknown Category"

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(report)
    )

    with pytest.raises(ValueError):
        agent.test_implementation(
            requirements=requirements,
            design=design,
            implementation=implementation
        )


def test_testing_agent_rejects_invalid_severity(monkeypatch):

    agent = TestingAgent()

    report = create_valid_testing_report()
    report["findings"][0]["severity"] = "Extreme"

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(report)
    )

    with pytest.raises(ValueError):
        agent.test_implementation(
            requirements=requirements,
            design=design,
            implementation=implementation
        )


def test_testing_agent_rejects_incomplete_report(monkeypatch):

    agent = TestingAgent()

    incomplete_report = {
        "summary": "Incomplete testing report.",
        "test_cases": []
    }

    monkeypatch.setattr(
        agent,
        "run",
        lambda **kwargs: json.dumps(incomplete_report)
    )

    with pytest.raises(ValueError):
        agent.test_implementation(
            requirements=requirements,
            design=design,
            implementation=implementation
        )
