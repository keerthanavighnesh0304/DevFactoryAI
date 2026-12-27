
from orchestrator.workflow import SoftwareFactoryOrchestrator


def prepare_workflow(orchestrator, monkeypatch):

    # Mock the three agents
    monkeypatch.setattr(
        orchestrator.requirements_agent,
        "analyze",
        lambda idea: "Mock requirements"
    )

    monkeypatch.setattr(
        orchestrator.design_agent,
        "design",
        lambda requirements: "Mock design"
    )

    monkeypatch.setattr(
        orchestrator.developer_agent,
        "develop",
        lambda **kwargs: {
            "summary": "Mock implementation",
            "files": [
                {
                    "path": "main.py",
                    "content": "print('Hello World')"
                }
            ]
        }
    )

    # Run workflow up to approval
    orchestrator.run_workflow("Build a sample application")


def test_approved_workflow(monkeypatch):

    orchestrator = SoftwareFactoryOrchestrator()

    prepare_workflow(orchestrator, monkeypatch)

    # Mock file creation
    saved_files = ["main.py"]

    def mock_write_files(**kwargs):
        assert kwargs["approved"] is True
        return saved_files

    monkeypatch.setattr(
        "orchestrator.workflow.write_generated_files",
        mock_write_files
    )

    # Approve project
    result = orchestrator.save_project(approved=True)

    assert result["status"] == "saved"
    assert result["created_files"] == saved_files


def test_rejected_workflow(monkeypatch):

    orchestrator = SoftwareFactoryOrchestrator()

    prepare_workflow(orchestrator, monkeypatch)

    # Reject approval
    try:
        orchestrator.save_project(approved=False)
        assert False, "Expected PermissionError"
    except PermissionError:
        pass

    assert orchestrator.project_state["status"] == "awaiting_approval"
    assert orchestrator.project_state["created_files"] == []
