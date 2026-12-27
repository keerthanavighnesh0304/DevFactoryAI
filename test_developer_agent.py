
import json
import pytest

from agents.developer_agent import DeveloperAgent


def create_valid_response():
    """Return a sample AI-generated implementation response."""
    return json.dumps({
        "summary": "A simple calculator application.",
        "files": [
            {
                "path": "main.py",
                "content": "print('Calculator application')"
            },
            {
                "path": "calculator.py",
                "content": "def add(a, b):\n    return a + b"
            }
        ]
    })


def create_developer():
    """Create a DeveloperAgent with a mocked AI response."""
    developer = DeveloperAgent()

    monkeypatch_response = create_valid_response()

    developer.run = lambda **kwargs: monkeypatch_response

    return developer


def test_developer_agent_generates_valid_implementation():
    developer = create_developer()

    result = developer.develop(
        requirements="Build a calculator.",
        design="Use a modular Python application."
    )

    assert result["summary"] == "A simple calculator application."
    assert len(result["files"]) == 2

    assert result["files"][0]["path"] == "main.py"
    assert result["files"][1]["path"] == "calculator.py"


def test_developer_agent_rejects_empty_requirements():
    developer = create_developer()

    with pytest.raises(ValueError):
        developer.develop(
            requirements="",
            design="Valid design"
        )


def test_developer_agent_rejects_empty_design():
    developer = create_developer()

    with pytest.raises(ValueError):
        developer.develop(
            requirements="Valid requirements",
            design=""
        )


def test_developer_agent_rejects_invalid_json(monkeypatch):
    developer = DeveloperAgent()

    monkeypatch.setattr(
        developer,
        "run",
        lambda **kwargs: "This is not valid JSON"
    )

    with pytest.raises(ValueError):
        developer.develop(
            requirements="Build a calculator.",
            design="Use Python."
        )


def test_developer_agent_rejects_path_traversal(monkeypatch):
    developer = DeveloperAgent()

    response = {
        "summary": "Invalid implementation",
        "files": [
            {
                "path": "../outside.py",
                "content": "print('unsafe')"
            }
        ]
    }

    monkeypatch.setattr(
        developer,
        "run",
        lambda **kwargs: json.dumps(response)
    )

    with pytest.raises(ValueError):
        developer.develop(
            requirements="Build a calculator.",
            design="Use Python."
        )


def test_developer_agent_rejects_duplicate_paths(monkeypatch):
    developer = DeveloperAgent()

    response = {
        "summary": "Duplicate file paths",
        "files": [
            {"path": "main.py", "content": "print('first')"},
            {"path": "main.py", "content": "print('second')"}
        ]
    }

    monkeypatch.setattr(
        developer,
        "run",
        lambda **kwargs: json.dumps(response)
    )

    with pytest.raises(ValueError):
        developer.develop(
            requirements="Build a calculator.",
            design="Use Python."
        )


def test_developer_agent_rejects_more_than_15_files(monkeypatch):
    developer = DeveloperAgent()

    response = {
        "summary": "Too many files",
        "files": [
            {
                "path": f"file_{i}.py",
                "content": "print('test')"
            }
            for i in range(16)
        ]
    }

    monkeypatch.setattr(
        developer,
        "run",
        lambda **kwargs: json.dumps(response)
    )

    with pytest.raises(ValueError):
        developer.develop(
            requirements="Build a calculator.",
            design="Use Python."
        )
