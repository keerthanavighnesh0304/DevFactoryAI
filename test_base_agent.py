
from agents.base_agent import BaseAgent


def test_base_agent_runs_task(monkeypatch):

    captured_arguments = {}

    # Mock the Gemini response function
    def mock_generate_response(**kwargs):
        captured_arguments.update(kwargs)
        return "Mock AI response"

    monkeypatch.setattr(
        "agents.base_agent.generate_response",
        mock_generate_response
    )

    # Create an agent
    agent = BaseAgent(
        name="Requirements Agent",
        role="Analyse software requirements."
    )

    # Execute a task
    result = agent.run(
        task="Analyse a student attendance system.",
        context="The system is intended for a college.",
        response_mime_type="application/json"
    )

    # Verify returned response
    assert result == "Mock AI response"

    # Verify prompt construction
    assert "Requirements Agent" in captured_arguments["prompt"]
    assert "Analyse software requirements." in captured_arguments["prompt"]
    assert "student attendance system" in captured_arguments["prompt"]
    assert "intended for a college" in captured_arguments["prompt"]

    # Verify Gemini configuration
    assert captured_arguments["response_mime_type"] == "application/json"
    assert "Requirements Agent" in captured_arguments["system_instruction"]
