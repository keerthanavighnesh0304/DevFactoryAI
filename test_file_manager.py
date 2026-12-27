
from core.file_manager import write_generated_files


def test_generated_files_are_created(tmp_path):

    # Sample implementation from Developer Agent
    implementation = {
        "files": [
            {
                "path": "backend/src/server.js",
                "content": "console.log('Backend created');"
            },
            {
                "path": "frontend/src/App.jsx",
                "content": "function App() { return 'Hello'; }"
            },
            {
                "path": "README.md",
                "content": "# Generated Project"
            }
        ],
        "summary": "Sample project for testing."
    }

    # Use an isolated temporary directory
    output_directory = tmp_path / "FileManagerTest"

    # Create generated files
    created_files = write_generated_files(
        implementation=implementation,
        output_root=str(output_directory),
        approved=True
    )

    # Verify the number of files created
    assert len(created_files) == 3

    # Verify that all files exist
    assert (
        output_directory / "backend/src/server.js"
    ).is_file()

    assert (
        output_directory / "frontend/src/App.jsx"
    ).is_file()

    assert (
        output_directory / "README.md"
    ).is_file()

    # Verify file content
    readme = output_directory / "README.md"

    assert readme.read_text(encoding="utf-8") == "# Generated Project"
