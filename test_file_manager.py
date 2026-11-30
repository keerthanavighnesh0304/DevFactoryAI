
from core.file_manager import write_generated_files


# Simulated output from the Developer Agent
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
    "summary": "Sample project for file creation testing."
}


output_directory = "generated_projects/FileManagerTest"

created_files = write_generated_files(
    implementation=implementation,
    output_root=output_directory,
    approved=True
)

print("\n========== FILE CREATION RESULT ==========")

for file_path in created_files:
    print("Created:", file_path)

print("\nTotal files created:", len(created_files))
