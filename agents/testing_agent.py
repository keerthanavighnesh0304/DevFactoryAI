
import json

from agents.base_agent import BaseAgent


class TestingAgent(BaseAgent):
    """
    Analyses generated software and prepares a structured
    software testing report.
    """

    __test__ = False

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

        Your task is to perform a comprehensive static software
        quality review and prepare a structured testing report.

        You must evaluate the implementation across these categories:

        1. FUNCTIONAL CORRECTNESS:
        Check whether the generated source code implements
        the functional requirements in the SRS.

        2. DESIGN COMPLIANCE:
        Compare the generated implementation against the SDD.
        Identify differences in architecture, technology stack,
        database, modules and component responsibilities.
        Do not automatically classify every difference as a defect.
        Distinguish justified deviations from unexplained deviations.

        3. SECURITY:
        Inspect authentication, password storage, authorization,
        input validation, secret handling and sensitive data exposure.

        4. DATABASE INTEGRITY:
        Inspect database constraints, relationships, duplicate
        records, transaction handling and data consistency.

        5. CODE QUALITY:
        Inspect error handling, maintainability and potential
        implementation defects.

        For every finding, provide evidence from the supplied
        source code wherever possible.

        Do not claim that the application was executed or tested.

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
                    "category": "Security",
                    "severity": "High",
                    "file_path": "src/index.js",
                    "description": "Potential implementation issue",
                    "evidence": "Relevant code observation",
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

        allowed_categories = {
            "Functional",
            "Design Compliance",
            "Security",
            "Authorization",
            "Database Integrity",
            "Code Quality"
        }

        category_aliases = {
            "FUNCTIONAL CORRECTNESS": "Functional",
            "FUNCTIONAL": "Functional",

            "DESIGN COMPLIANCE": "Design Compliance",

            "SECURITY": "Security",

            "AUTHORIZATION": "Authorization",

            "DATABASE INTEGRITY": "Database Integrity",

            "CODE QUALITY": "Code Quality"
        }

        required_finding_fields = [
            "id",
            "category",
            "severity",
            "file_path",
            "description",
            "evidence",
            "recommendation"
        ]

        for finding in findings:
            if not isinstance(finding, dict):
                raise ValueError("Invalid finding.")

            # Check required fields
            for field in required_finding_fields:
                if not isinstance(finding.get(field), str):
                    raise ValueError(
                        f"Invalid or missing finding field: {field}"
                    )

            # Check category
            # Normalize category names returned by Gemini
            original_category = finding["category"].strip().upper()

            normalized_category = category_aliases.get(
                original_category
            )

            if normalized_category is None:
                raise ValueError(
                    f"Invalid finding category: {finding['category']}"
                )

            # Store the standardized category
            finding["category"] = normalized_category

            # Check severity
            if finding["severity"] not in allowed_severities:
                raise ValueError(
                    f"Invalid finding severity: {finding['severity']}"
                )

            # Check important text fields
            for field in ["id", "description", "evidence", "recommendation"]:
                if not finding[field].strip():
                    raise ValueError(
                        f"Finding field cannot be empty: {field}"
                    )

        if not all(isinstance(item, str) for item in unverified):
            raise ValueError("Unverified requirements must be strings.")

        return result
