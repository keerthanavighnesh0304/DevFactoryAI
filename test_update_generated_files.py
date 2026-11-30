from pathlib import Path
from tempfile import TemporaryDirectory

from core.file_manager import update_generated_files


def test_update_generated_files():

    with TemporaryDirectory() as temp_dir:

        project_root = Path(temp_dir)

        # Create an existing generated file
        main_file = project_root / "main.py"
        main_file.write_text(
            'print("Original version")',
            encoding="utf-8"
        )

        fixes = [
            {
                "file_path": "main.py",
                "corrected_content": 'print("Updated version")',
                "finding_ids": ["F1"]
            }
        ]

        # Test 1: Updating without approval
        try:
            update_generated_files(
                fixes=fixes,
                output_root=str(project_root),
                allowed_files=[str(main_file)],
                approved=False
            )
        except PermissionError:
            print("Test 1 passed: Approval is required.")

        # Test 2: Updating with approval
        updated = update_generated_files(
            fixes=fixes,
            output_root=str(project_root),
            allowed_files=[str(main_file)],
            approved=True
        )

        content = main_file.read_text(encoding="utf-8")

        assert "Updated version" in content
        assert "Original version" not in content

        print("Test 2 passed: Existing file updated successfully.")
        print("Updated files:", updated)

        # Test 3: Unauthorized file update
        unauthorized_fix = [
            {
                "file_path": "secret.py",
                "corrected_content": 'print("Unauthorized")',
                "finding_ids": ["F2"]
            }
        ]

        try:
            update_generated_files(
                fixes=unauthorized_fix,
                output_root=str(project_root),
                allowed_files=[str(main_file)],
                approved=True
            )
        except PermissionError:
            print("Test 3 passed: Unauthorized file update blocked.")

        assert not (project_root / "secret.py").exists()


if __name__ == "__main__":
    test_update_generated_files()