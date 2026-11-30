
from orchestrator.workflow import SoftwareFactoryOrchestrator


def test_retesting_cycle():

    factory = SoftwareFactoryOrchestrator()

    # Simulate the state after an approved fix.
    original_report = {
        "summary": "Original review",
        "test_cases": [{"id": "T1"}],
        "findings": [{"id": "F1"}]
    }

    factory.project_state = {
        "status": "saved",
        "requirements": {"overview": "Test project"},
        "design": {"architecture": "Test architecture"},
        "implementation": {
            "summary": "Updated project",
            "files": [
                {
                    "path": "main.py",
                    "content": 'print("Fixed")'
                }
            ]
        },
        "testing_report": original_report,
        "testing_history": [],
        "testing_status": "ready_for_rerun",
        "debugging_report": {"fixes": [{"file_path": "main.py"}]},
        "debugging_status": "completed",
        "fix_status": "applied"
    }

    # Replace the real Testing Agent with a controlled test double.
    class FakeTestingAgent:
        def test_implementation(self, requirements, design, implementation):
            assert "Fixed" in implementation["files"][0]["content"]

            return {
                "summary": "Updated review",
                "test_cases": [{"id": "T2"}],
                "findings": []
            }

    factory.testing_agent = FakeTestingAgent()

    result = factory.run_static_review()

    # Verify the new report.
    assert result["testing_report"]["summary"] == "Updated review"

    # Verify the original report was preserved.
    assert len(result["testing_history"]) == 1
    assert result["testing_history"][0]["summary"] == "Original review"

    # Verify debugging state was reset.
    assert result["debugging_report"] is None
    assert result["debugging_status"] == "not_started"
    assert result["fix_status"] == "not_started"

    assert result["testing_status"] == "completed"

    print("\nAll re-testing cycle checks passed!")


if __name__ == "__main__":
    test_retesting_cycle()
