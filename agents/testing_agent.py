
import json

from agents.base_agent import BaseAgent


class TestingAgent(BaseAgent):
    """
    Analyses generated software and prepares a structured
    software testing report.
    """

    def __init__(self):
        super().__init__(
            name="Testing Agent",
            role=(
                "You are an experienced software test engineer. "
                "Your responsibility is to analyse software "
                "requirements, design and implementation, identify "
                "potential defects, and prepare meaningful test cases."
            )
        )

    def test_implementation(
        self,
        requirements: str,
        design: str,
        implementation: dict
    ) -> dict:
        """
        Analyse an implementation and generate a test report.
        This method does not execute the generated application.
        """

        if not requirements.strip():
            raise ValueError("Requirements cannot be empty.")

        if not design.strip():
            raise ValueError("Design cannot be empty.")

        if not isinstance(implementation, dict):
            raise ValueError("Implementation must be a dictionary.")

        files = implementation.get("files")

        if not isinstance(files, list) or not files:
            raise ValueError("No implementation files provided.")

        # Prepare source files for analysis
        source_code = []

        for file in files:
            if not isinstance(file, dict):
                raise ValueError("Invalid implementation file.")

            path = file.get("path")
            content = file.get("content")

            if not isinstance(path, str) or not path.strip():
                raise ValueError("Invalid implementation file path.")

            if not isinstance(content, str):
                raise ValueError("Invalid implementation file content.")

            source_code.append(
                f"""
                FILE: {path}

                SOURCE CODE:
                {content}
                """
            )

        combined_source = "\n".join(source_code)

        task = f"""
        Analyse the following software project.

        SOFTWARE REQUIREMENTS SPECIFICATION:
        {requirements}

        SOFTWARE DESIGN DOCUMENT:
        {design}

        GENERATED SOURCE CODE:
        {combined_source}

        Your task is to perform a static implementation review
        and prepare a software testing report.

        Return valid JSON only, using this exact structure:

        {{
            "summary": "Overall testing analysis",
            "test_cases": [
                {{
                    "id": "TC1",
                    "requirement_id": "FR1",
                    "description": "What is being tested",
                    "type": "Functional",
                    "expected_result": "Expected behaviour"
                }}
            ],
            "findings": [
                {{
                    "id": "F1",
                    "severity": "High",
                    "description": "Potential implementation issue",
                    "recommendation": "How to address it"
                }}
            ],
            "unverified_requirements": [
                "Requirements that cannot be confirmed from source inspection"
            ]
        }}

        Important rules:
        1. Return valid JSON only, without Markdown fences.
        2. Derive test cases from the supplied requirements.
        3. Reference requirement IDs when available.
        4. Inspect the supplied source code before reporting findings.
        5. Do not claim that a test was executed.
        6. Distinguish confirmed code observations from potential issues.
        7. Do not invent test results.
        8. Use severity values: Critical, High, Medium, Low.
        9. Mention requirements that cannot be verified by static inspection.
        10. Include both positive and negative test cases where relevant.
        """

        response = self.run(task=task)

        try:
            result = json.loads(response)
        except json.JSONDecodeError as error:
            raise ValueError(
                "Testing Agent returned invalid JSON."
            ) from error

        # Validate report structure
        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object.")

        summary = result.get("summary")
        test_cases = result.get("test_cases")
        findings = result.get("findings")
        unverified = result.get("unverified_requirements")

        if not isinstance(summary, str) or not summary.strip():
            raise ValueError("Testing summary is missing.")

        if not isinstance(test_cases, list):
            raise ValueError("Test cases must be a list.")

        if not isinstance(findings, list):
            raise ValueError("Findings must be a list.")

        if not isinstance(unverified, list):
            raise ValueError(
                "Unverified requirements must be a list."
            )

        # Validate individual test cases
        for case in test_cases:
            if not isinstance(case, dict):
                raise ValueError("Invalid test case.")

            required_fields = [
                "id",
                "requirement_id",
                "description",
                "type",
                "expected_result"
            ]

            for field in required_fields:
                if not isinstance(case.get(field), str):
                    raise ValueError(
                        f"Invalid or missing test case field: {field}"
                    )

        # Validate individual findings
        allowed_severities = {
            "Critical", "High", "Medium", "Low"
        }

        for finding in findings:
            if not isinstance(finding, dict):
                raise ValueError("Invalid finding.")

            if not isinstance(finding.get("id"), str):
                raise ValueError("Finding ID is missing.")

            if finding.get("severity") not in allowed_severities:
                raise ValueError("Invalid finding severity.")

            if not isinstance(finding.get("description"), str):
                raise ValueError("Finding description is missing.")

            if not isinstance(finding.get("recommendation"), str):
                raise ValueError("Finding recommendation is missing.")

        if not all(isinstance(item, str) for item in unverified):
            raise ValueError("Unverified requirements must be strings.")

        return result
