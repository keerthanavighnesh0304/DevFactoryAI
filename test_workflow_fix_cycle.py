
from pathlib import Path
from tempfile import TemporaryDirectory

from orchestrator.workflow import SoftwareFactoryOrchestrator


def test_workflow_fix_cycle():

    with TemporaryDirectory() as temp_dir:

        # Create a sample generated project.
        project_root = Path(temp_dir)
        main_file = project_root / "main.py"

        original_code = 'print("Original calculator")'

        main_file.write_text(
            original_code,
            encoding="utf-8"
        )

        factory = SoftwareFactoryOrchestrator()

        # Simulate the state after generation, saving,
        # testing and debugging.
        factory.project_state = {
            "project_id": "test_project",
            "output_directory": str(project_root),
            "created_files": [str(main_file)],
            "status": "saved",

            "implementation": {
                "summary": "Sample calculator",
                "files": [
                    {
                        "path": "main.py",
                        "content": original_code
                    }
                ]
            },

            "debugging_report": {
                "summary": "Corrected calculator implementation",
                "fixes": [
                    {
                        "file_path": "main.py",
                        "corrected_content": 'print("Fixed calculator")',
                        "finding_ids": ["F1"]
                    }
                ]
            },

            "testing_status": "completed",
            "debugging_status": "completed",
            "fix_status": "awaiting_approval"
        }

        # TEST 1: Approval must be required.
        try:
            factory.apply_fixes(approved=False)
            raise AssertionError("Unapproved fix was accepted.")
        except PermissionError:
            print("Test 1 passed: Unapproved fixes were rejected.")

        # Confirm that the original file remains unchanged.
        assert main_file.read_text(encoding="utf-8") == original_code

        # TEST 2: Apply approved fixes.
        result = factory.apply_fixes(approved=True)

        updated_content = main_file.read_text(encoding="utf-8")

        assert "Fixed calculator" in updated_content
        assert "Original calculator" not in updated_content

        print("Test 2 passed: Approved fix updated the file.")

        # TEST 3: Verify in-memory implementation.
        memory_content = result["implementation"]["files"][0]["content"]

        assert "Fixed calculator" in memory_content

        print("Test 3 passed: In-memory implementation updated.")

        # TEST 4: Verify workflow state.
        assert result["fix_status"] == "applied"
        assert result["testing_status"] == "ready_for_rerun"

        print("Test 4 passed: Workflow is ready for another review.")

        print("\nAll fix-cycle tests passed!")


if __name__ == "__main__":
    test_workflow_fix_cycle()
