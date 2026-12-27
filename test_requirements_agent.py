
import pytest

from agents.requirements_agent import RequirementsAgent


def test_requirements_agent_analyzes_software_idea(monkeypatch):

    agent = RequirementsAgent()

    captured_task = {}

    # Mock BaseAgent.run()
    def mock_run(task):
        captured_task["task"] = task
        return "Mock Software Requirements Specification"

    monkeypatch.setattr(agent, "run", mock_run)

    software_idea = """
    Build a student attendance management system.
    Teachers should be able to mark attendance.
    Students should view their attendance percentage.
    """

    result = agent.analyze(software_idea)

    # Verify returned requirements
    assert result == "Mock Software Requirements Specification"

    # Verify the task contains the software idea
    assert "student attendance management system" in captured_task["task"]

    # Verify the expected requirements sections
    assert "Project Overview" in captured_task["task"]
    assert "Stakeholders and User Roles" in captured_task["task"]
    assert "Functional Requirements" in captured_task["task"]
    assert "Non-Functional Requirements" in captured_task["task"]
    assert "Open Questions for the Stakeholders" in captured_task["task"]


def test_requirements_agent_rejects_empty_idea():

    agent = RequirementsAgent()

    with pytest.raises(ValueError, match="Software idea cannot be empty"):
        agent.analyze("")

    with pytest.raises(ValueError, match="Software idea cannot be empty"):
        agent.analyze("   ")
