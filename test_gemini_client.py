
from types import SimpleNamespace

import pytest

from core import gemini_client


def test_generate_response_success(monkeypatch):

    captured_arguments = {}

    def mock_generate_content(**kwargs):
        captured_arguments.update(kwargs)
        return SimpleNamespace(
            text="The SDLC is a structured software development process."
        )

    monkeypatch.setattr(
        gemini_client._client.models,
        "generate_content",
        mock_generate_content
    )

    result = gemini_client.generate_response(
        prompt="Explain SDLC.",
        system_instruction="You are a software engineer."
    )

    assert result == (
        "The SDLC is a structured software development process."
    )

    assert captured_arguments["model"] == gemini_client.MODEL_ID
    assert captured_arguments["contents"] == "Explain SDLC."

    config = captured_arguments["config"]

    assert config.system_instruction == "You are a software engineer."
    assert config.temperature == 0.2
    assert config.response_mime_type == "text/plain"


def test_generate_response_with_custom_configuration(monkeypatch):

    captured_arguments = {}

    def mock_generate_content(**kwargs):
        captured_arguments.update(kwargs)
        return SimpleNamespace(text='{"result": "success"}')

    monkeypatch.setattr(
        gemini_client._client.models,
        "generate_content",
        mock_generate_content
    )

    result = gemini_client.generate_response(
        prompt="Generate JSON.",
        system_instruction="Return structured JSON.",
        temperature=0.5,
        response_mime_type="application/json"
    )

    assert result == '{"result": "success"}'

    config = captured_arguments["config"]

    assert config.temperature == 0.5
    assert config.response_mime_type == "application/json"


def test_generate_response_rejects_empty_response(monkeypatch):

    def mock_generate_content(**kwargs):
        return SimpleNamespace(text=None)

    monkeypatch.setattr(
        gemini_client._client.models,
        "generate_content",
        mock_generate_content
    )

    with pytest.raises(RuntimeError, match="Gemini returned an empty response"):
        gemini_client.generate_response(
            prompt="Explain SDLC."
        )
