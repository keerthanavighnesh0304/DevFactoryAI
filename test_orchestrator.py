
from orchestrator.workflow import SoftwareFactoryOrchestrator


def test_orchestrator_runs_workflow(monkeypatch):

    # Create the orchestrator
    orchestrator = SoftwareFactoryOrchestrator()

    # Prepare mock responses
    mock_requirements = "Student attendance system requirements"
    mock_design = "Student attendance system design"

    mock_implementation = {
        "summary": "Student attendance system implementation",
        "files": [
            {
                "path": "main.py",
                "content": "print('Attendance System')"
            }
        ]
    }

    # Replace actual agent methods with mock responses
    monkeypatch.setattr(
        orchestrator.requirements_agent,
        "analyze",
        lambda idea: mock_requirements
    )

    monkeypatch.setattr(
        orchestrator.design_agent,
        "design",
        lambda requirements: mock_design
    )

    monkeypatch.setattr(
        orchestrator.developer_agent,
        "develop",
        lambda **kwargs: mock_implementation
    )

    # Execute workflow
    result = orchestrator.run_workflow(
        "Build a student attendance management system"
    )

    # Verify workflow results
    assert result["status"] == "awaiting_approval"

    assert result["requirements"] == mock_requirements

    assert result["design"] == mock_design

    assert result["implementation"] == mock_implementation

    assert result["created_files"] == []

    assert result["testing_status"] == "not_started"
