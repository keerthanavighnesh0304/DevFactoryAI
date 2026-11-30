
import json
from pathlib import PurePosixPath

from agents.base_agent import BaseAgent


class DeveloperAgent(BaseAgent):
    """
    Generates source code based on the SRS and SDD.
    """

    def __init__(self):
        super().__init__(
            name="Developer Agent",
            role=(
                "You are an experienced software developer. "
                "Your responsibility is to implement software "
                "based on the supplied requirements and design."
            )
        )

    def develop(self, requirements: str, design: str) -> dict:
        """
        Generate project files in a structured JSON format.
        """

        if not requirements.strip():
            raise ValueError("Requirements cannot be empty.")

        if not design.strip():
            raise ValueError("Design cannot be empty.")

        task = f"""
        Implement the software described in these documents.

        SOFTWARE REQUIREMENTS SPECIFICATION:
        {requirements}

        SOFTWARE DESIGN DOCUMENT:
        {design}

        Return your implementation in the following JSON format:

        {{
            "files": [
                {{
                    "path": "relative/path/to/file.py",
                    "content": "complete source code as a string"
                }}
            ],
            "summary": "Brief explanation of the implementation"
        }}

        Important rules:
        1. Return valid JSON only. Do not use Markdown code fences.
        2. Include complete source code, not pseudocode.
        3. Follow the supplied design as closely as practical.
        4. Generate a small, understandable initial implementation.
        5. Do not include secrets, API keys or passwords.
        6. Use relative file paths only.
        7. Do not use paths containing '..' or absolute paths.
        8. Do not generate more than 10 files.
        9. Include a useful implementation summary.
        """

        response = self.run(task=task)

        try:
            result = json.loads(response)
        except json.JSONDecodeError as error:
            raise ValueError(
                "Developer Agent returned invalid JSON."
            ) from error

        # Validate the overall response structure
        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object.")

        files = result.get("files")
        summary = result.get("summary")

        if not isinstance(files, list) or not files:
            raise ValueError("No valid project files were generated.")

        if len(files) > 10:
            raise ValueError("Developer Agent generated too many files.")

        if not isinstance(summary, str) or not summary.strip():
            raise ValueError("Implementation summary is missing.")

        # Validate every generated file
        seen_paths = set()

        for file in files:
            if not isinstance(file, dict):
                raise ValueError("Invalid file entry.")

            path = file.get("path")
            content = file.get("content")

            if not isinstance(path, str) or not path.strip():
                raise ValueError("File path is missing.")

            if not isinstance(content, str):
                raise ValueError("File content must be a string.")

            # Normalize separators for path validation
            normalized_path = path.replace("\\", "/")
            parsed_path = PurePosixPath(normalized_path)

            if (
                parsed_path.is_absolute()
                or ".." in parsed_path.parts
                or not parsed_path.parts
                or ":" in normalized_path
            ):
                raise ValueError(
                    f"Unsafe file path generated: {path}"
                )

            if normalized_path in seen_paths:
                raise ValueError(
                    f"Duplicate file path generated: {path}"
                )

            seen_paths.add(normalized_path)

        return result
