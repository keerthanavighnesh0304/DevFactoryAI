
import json

from agents.base_agent import BaseAgent


class DebuggingAgent(BaseAgent):
    """
    Analyses testing findings and proposes
    corrections to generated software.
    """

    def __init__(self):
        super().__init__(
            name="Debugging Agent",
            role=(
                "You are an experienced software debugging engineer. "
                "Your responsibility is to analyse software defects, "
                "identify their root causes and propose reliable "
                "code corrections."
            )
        )

    def debug_implementation(
        self,
        requirements: str,
        implementation: dict,
        testing_report: dict
    ) -> dict:
        """
        Analyse testing findings and propose corrected source files.
        This method does not modify original files.
        """

        # 1. Validate inputs
        if not isinstance(requirements, str) or not requirements.strip():
            raise ValueError("Requirements cannot be empty.")

        if not isinstance(implementation, dict):
            raise ValueError("Implementation must be a dictionary.")

        if not isinstance(testing_report, dict):
            raise ValueError("Testing report must be a dictionary.")

        files = implementation.get("files")
        findings = testing_report.get("findings")

        if not isinstance(files, list) or not files:
            raise ValueError("No implementation files provided.")

        if not isinstance(findings, list):
            raise ValueError("Testing findings must be a list.")

        if not findings:
            return {
                "summary": "No issues were reported. No fixes required.",
                "fixes": []
            }

        # 2. Prepare original source code
        source_code = []
        original_paths = set()

        for file in files:
            if not isinstance(file, dict):
                raise ValueError("Invalid implementation file.")

            path = file.get("path")
            content = file.get("content")

            if not isinstance(path, str) or not path.strip():
                raise ValueError("Invalid implementation file path.")

            if not isinstance(content, str):
                raise ValueError("Invalid implementation file content.")

            if path in original_paths:
                raise ValueError(f"Duplicate original file path: {path}")

            original_paths.add(path)

            source_code.append(
                f"""
                FILE: {path}

                SOURCE CODE:
                {content}
                """
            )

        combined_source = "\n".join(source_code)

        # 3. Prepare allowed finding IDs
        allowed_finding_ids = set()

        for finding in findings:
            if not isinstance(finding, dict):
                raise ValueError("Invalid testing finding.")

            finding_id = finding.get("id")

            if not isinstance(finding_id, str) or not finding_id.strip():
                raise ValueError("Invalid finding ID.")

            allowed_finding_ids.add(finding_id)

        # 4. Prepare Gemini prompt
        task = f"""
        You are debugging a generated software project.

        SOFTWARE REQUIREMENTS:
        {requirements}

        ORIGINAL IMPLEMENTATION:
        {combined_source}

        TESTING REPORT:
        {json.dumps(testing_report, indent=2)}

        Analyse the reported findings and propose corrections.

        RULES:

        1. Examine the original source code before proposing fixes.
        2. Address the reported findings.
        3. Do not modify unrelated files.
        4. Preserve existing functionality.
        5. Follow the supplied software requirements.
        6. Return complete corrected file contents.
        7. Do not return partial code snippets.
        8. Do not invent file paths.
        9. If a finding cannot be fixed confidently,
           explain why and do not invent a correction.
        10. Never claim that the corrected application
            was executed or tested.
        11. Include all relevant finding IDs for every proposed fix.
        12. Return only ONE fix entry per file.
        13. Combine multiple corrections affecting the same file.
        14. Ensure each corrected file addresses all associated findings.

        Return valid JSON only using this structure:

        {{
            "summary": "Summary of proposed corrections",
            "fixes": [
                {{
                    "finding_ids": ["F1", "F2"],
                    "file_path": "main.py",
                    "issue": "Description of the original issue",
                    "explanation": "Explanation of the proposed correction",
                    "corrected_content": "Complete corrected source code"
                }}
            ]
        }}
        """

        # 5. Call Gemini
        response = self.run(task=task)

        # 6. Extract JSON from the response
        if not isinstance(response, str) or not response.strip():
            raise ValueError(
                "Debugging Agent received an empty response."
            )

        cleaned_response = response.strip()

        # Remove Markdown code fences if present
        if cleaned_response.startswith("```"):
            lines = cleaned_response.splitlines()

            if lines[-1].strip() == "```":
                lines = lines[1:-1]
                cleaned_response = "\n".join(lines).strip()

        try:
            # Handle JSON surrounded by explanatory text
            start = cleaned_response.find("{")

            if start == -1:
                raise ValueError("No JSON object found in response.")

            result, _ = json.JSONDecoder().raw_decode(
                cleaned_response[start:]
            )

        except (json.JSONDecodeError, ValueError) as error:
            print("\nInvalid Debugging Agent response:")
            print(repr(response[:1000]))

            raise ValueError(
                "Debugging Agent returned invalid JSON."
            ) from error

        # 7. Validate response structure
        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object.")

        summary = result.get("summary")
        fixes = result.get("fixes")

        if not isinstance(summary, str) or not summary.strip():
            raise ValueError("Debugging summary is missing.")

        if not isinstance(fixes, list):
            raise ValueError("Fixes must be a list.")

        seen_paths = set()

        required_fields = [
            "finding_ids",
            "file_path",
            "issue",
            "explanation",
            "corrected_content"
        ]

        # 8. Validate individual fixes
        for fix in fixes:
            if not isinstance(fix, dict):
                raise ValueError("Invalid fix entry.")

            for field in required_fields:
                if field not in fix:
                    raise ValueError(
                        f"Missing fix field: {field}"
                    )

            finding_ids = fix["finding_ids"]

            if (
                not isinstance(finding_ids, list)
                or not finding_ids
            ):
                raise ValueError(
                    "Finding IDs must be a non-empty list."
                )

            if not all(
                isinstance(item, str)
                and item in allowed_finding_ids
                for item in finding_ids
            ):
                raise ValueError(
                    "Unknown finding ID in proposed fix."
                )

            for field in [
                "file_path",
                "issue",
                "explanation",
                "corrected_content"
            ]:
                if not isinstance(fix[field], str):
                    raise ValueError(
                        f"Invalid fix field: {field}"
                    )

            file_path = fix["file_path"]

            if file_path not in original_paths:
                raise ValueError(
                    "Debugging Agent proposed an unknown file path."
                )

            if file_path in seen_paths:
                raise ValueError(
                    "Duplicate file path in proposed fixes."
                )

            if not fix["issue"].strip():
                raise ValueError("Fix issue cannot be empty.")

            if not fix["explanation"].strip():
                raise ValueError("Fix explanation cannot be empty.")

            if not fix["corrected_content"].strip():
                raise ValueError(
                    "Corrected content cannot be empty."
                )

            seen_paths.add(file_path)

        # 9. Return validated debugging report
        return result
