
from pathlib import Path
from uuid import uuid4

from agents.requirements_agent import RequirementsAgent
from agents.design_agent import DesignAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent

from core.file_manager import write_generated_files


class SoftwareFactoryOrchestrator:
    """
    Coordinates agents and manages project generation.
    """

    def __init__(self):
        self.requirements_agent = RequirementsAgent()
        self.design_agent = DesignAgent()
        self.developer_agent = DeveloperAgent()
        self.testing_agent = TestingAgent()

        self.project_state = {}

    def run_workflow(self, software_idea: str) -> dict:
        """
        Generate requirements, design and source code.
        Wait for approval before writing files.
        """

        if not software_idea.strip():
            raise ValueError("Software idea cannot be empty.")

        # Generate a unique project directory name
        project_id = f"project_{uuid4().hex[:8]}"

        project_root = (
            Path(__file__).resolve().parent.parent
            / "generated_projects"
            / project_id
        )

        self.project_state = {
            "project_id": project_id,
            "software_idea": software_idea,
            "requirements": None,
            "design": None,
            "implementation": None,
            "output_directory": str(project_root),
            "created_files": [],
            "testing_report": None,
            "testing_status": "not_started",
            "status": "started"
        }

        try:
            # STEP 1: Requirements
            print("\n========== STAGE 1: REQUIREMENTS ==========")

            requirements = self.requirements_agent.analyze(
                software_idea
            )

            self.project_state["requirements"] = requirements

            print("\nRequirements analysis completed.")

            # STEP 2: Design
            print("\n========== STAGE 2: DESIGN ==========")

            design = self.design_agent.design(requirements)

            self.project_state["design"] = design

            print("\nSoftware design completed.")

            # STEP 3: Development
            print("\n========== STAGE 3: DEVELOPMENT ==========")

            implementation = self.developer_agent.develop(
                requirements=requirements,
                design=design
            )

            self.project_state["implementation"] = implementation

            print("\nSource code generation completed.")

            # Wait for user approval before writing files
            self.project_state["status"] = "awaiting_approval"

            print("\n========== AWAITING APPROVAL ==========")

            return self.project_state

        except Exception as error:
            self.project_state["status"] = "failed"
            self.project_state["error"] = str(error)

            print(f"\nWorkflow failed: {error}")

            raise

    def save_project(self, approved: bool) -> dict:
        """
        Save the generated implementation only after approval.
        """

        if not self.project_state:
            raise RuntimeError("No project has been generated.")

        if self.project_state["status"] != "awaiting_approval":
            raise RuntimeError(
                "Project is not waiting for approval."
            )

        if not approved:
            raise PermissionError(
                "Project file creation was not approved."
            )

        try:
            created_files = write_generated_files(
                implementation=self.project_state["implementation"],
                output_root=self.project_state["output_directory"],
                approved=True
            )

            self.project_state["created_files"] = created_files
            self.project_state["status"] = "saved"

            print("\n========== PROJECT SAVED ==========")

            for file_path in created_files:
                print("Created:", file_path)

            return self.project_state

        except Exception as error:
            self.project_state["status"] = "failed"
            self.project_state["error"] = str(error)

            raise

    def run_static_review(self) -> dict:
        """
        Run an AI-based static review of the saved implementation.
        This does not execute the generated application.
        """
        if not self.project_state:
            raise RuntimeError("No project has been generated.")

        if self.project_state["status"] != "saved":
            raise RuntimeError("Save the project before running static review.")

        if self.project_state["testing_status"] == "completed":
            raise RuntimeError("Static review has already been completed.")

        self.project_state["testing_status"] = "running"

        try:
            print("\n========== STAGE 4: STATIC CODE REVIEW ==========")

            report = self.testing_agent.test_implementation(
                requirements=self.project_state["requirements"],
                design=self.project_state["design"],
                implementation=self.project_state["implementation"]
            )

            self.project_state["testing_report"] = report
            self.project_state["testing_status"] = "completed"

            print("\nStatic review completed.")
            print("Test cases generated:", len(report["test_cases"]))
            print("Potential findings:", len(report["findings"]))

            return self.project_state

        except Exception as error:
            self.project_state["testing_status"] = "failed"
            self.project_state["testing_error"] = str(error)

            print(f"\nStatic review failed: {error}")
            raise