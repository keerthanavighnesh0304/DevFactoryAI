
import pytest

from core.file_manager import write_generated_files


def test_path_traversal_is_blocked(tmp_path):

    unsafe_implementation = {
        "files": [
            {
                "path": "../../.env",
                "content": "MALICIOUS CONTENT"
            }
        ]
    }

    output_directory = tmp_path / "SecurityTest"

    with pytest.raises(ValueError):
        write_generated_files(
            implementation=unsafe_implementation,
            output_root=str(output_directory),
            approved=True
        )

    # The output directory should not have been created
    assert not output_directory.exists()


def test_existing_files_cannot_be_overwritten(tmp_path):

    implementation = {
        "files": [
            {
                "path": "README.md",
                "content": "# First version"
            }
        ]
    }

    output_directory = tmp_path / "OverwriteTest"

    # First creation should succeed
    write_generated_files(
        implementation=implementation,
        output_root=str(output_directory),
        approved=True
    )

    # Second creation should fail
    with pytest.raises(FileExistsError):
        write_generated_files(
            implementation=implementation,
            output_root=str(output_directory),
            approved=True
        )

    # Original content must remain unchanged
    readme = output_directory / "README.md"

    assert readme.read_text(encoding="utf-8") == "# First version"


def test_file_creation_requires_approval(tmp_path):

    implementation = {
        "files": [
            {
                "path": "README.md",
                "content": "# Generated Project"
            }
        ]
    }

    output_directory = tmp_path / "ApprovalTest"

    with pytest.raises(PermissionError):
        write_generated_files(
            implementation=implementation,
            output_root=str(output_directory),
            approved=False
        )

    assert not output_directory.exists()
