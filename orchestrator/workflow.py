
from pathlib import Path
from uuid import uuid4

from agents.requirements_agent import RequirementsAgent
from agents.design_agent import DesignAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent

from core.file_manager import (
    write_generated_files,
    update_generated_files
)

from core.fix_manager import apply_approved_fixes


class SoftwareFactoryOrchestrator:
    """
    Coordinates agents and manages the complete software
    generation, testing and debugging workflow.
    """

    def __init__(self):
        self.requirements_agent = RequirementsAgent()
        self.design_agent = DesignAgent()
        self.developer_agent = DeveloperAgent()
        self.testing_agent = TestingAgent()
        self.debugging_agent = DebuggingAgent()

        self.project_state = {}

    def run_workflow(self, software_idea: str) -> dict:
        """
        Generate requirements, design and source code.
        Wait for approval before writing files.
        """

        if not isinstance(software_idea, str) or not software_idea.strip():
            raise ValueError("Software idea cannot be empty.")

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
            "testing_history": [],
            "testing_status": "not_started",

            "debugging_report": None,
            "debugging_status": "not_started",

            "fix_status": "not_started",

            "status": "started"
        }

        try:
            # STAGE 1: REQUIREMENTS
            print("\n========== STAGE 1: REQUIREMENTS ==========")

            requirements = self.requirements_agent.analyze(
                software_idea
            )

            self.project_state["requirements"] = requirements

            print("\nRequirements analysis completed.")

            # STAGE 2: DESIGN
            print("\n========== STAGE 2: DESIGN ==========")

            design = self.design_agent.design(requirements)

            self.project_state["design"] = design

            print("\nSoftware design completed.")

            # STAGE 3: DEVELOPMENT
            print("\n========== STAGE 3: DEVELOPMENT ==========")

            implementation = self.developer_agent.develop(
                requirements=requirements,
                design=design
            )

            self.project_state["implementation"] = implementation

            print("\nSource code generation completed.")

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
        Save generated files after explicit approval.
        """

        if not self.project_state:
            raise RuntimeError("No project has been generated.")

        if self.project_state["status"] != "awaiting_approval":
            raise RuntimeError(
                "Project is not waiting for approval."
            )

        if approved is not True:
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
        Run an AI-based static review of the current implementation.
        Can run initially or after approved fixes.
        """

        if not self.project_state:
            raise RuntimeError("No project has been generated.")

        if self.project_state["status"] != "saved":
            raise RuntimeError(
                "Save the project before running static review."
            )

        current_status = self.project_state["testing_status"]

        if current_status == "running":
            raise RuntimeError("Static review is already running.")

        if current_status == "completed":
            raise RuntimeError(
                "Static review is already completed. "
                "Apply fixes before running it again."
            )

        if current_status not in (
            "not_started",
            "ready_for_rerun",
            "failed"
        ):
            raise RuntimeError(
                f"Cannot run static review from status: {current_status}"
            )

        previous_report = self.project_state["testing_report"]

        self.project_state["testing_status"] = "running"

        try:
            print("\n========== STATIC CODE REVIEW ==========")

            report = self.testing_agent.test_implementation(
                requirements=self.project_state["requirements"],
                design=self.project_state["design"],
                implementation=self.project_state["implementation"]
            )

            # Preserve the previous report only after the new
            # review has completed successfully.
            if previous_report is not None:
                self.project_state["testing_history"].append(
                    previous_report
                )

            self.project_state["testing_report"] = report
            self.project_state["testing_status"] = "completed"

            # Reset debugging state for the new testing report.
            self.project_state["debugging_report"] = None
            self.project_state["debugging_status"] = "not_started"
            self.project_state["fix_status"] = "not_started"

            print("\nStatic review completed.")
            print("Test cases generated:", len(report["test_cases"]))
            print("Potential findings:", len(report["findings"]))

            if previous_report is not None:
                print("Previous testing report preserved in history.")

            return self.project_state

        except Exception as error:
            self.project_state["testing_status"] = "failed"
            self.project_state["testing_error"] = str(error)

            print(f"\nStatic review failed: {error}")
            raise

        

    def run_debugging(self) -> dict:
        """
        Ask the Debugging Agent to propose corrections
        based on the latest static review.
        """

        if not self.project_state:
            raise RuntimeError("No project has been generated.")

        if self.project_state["status"] != "saved":
            raise RuntimeError("Save the project before debugging.")

        if self.project_state["testing_status"] != "completed":
            raise RuntimeError(
                "Complete static review before debugging."
            )

        if self.project_state["debugging_status"] == "running":
            raise RuntimeError("Debugging is already running.")

        if self.project_state["fix_status"] == "awaiting_approval":
            raise RuntimeError(
                "Review or reject the pending fixes first."
            )

        testing_report = self.project_state["testing_report"]

        if not testing_report.get("findings"):
            self.project_state["debugging_status"] = "no_findings"
            self.project_state["debugging_report"] = {
                "summary": "No findings were reported.",
                "fixes": []
            }
            self.project_state["fix_status"] = "no_fixes"

            print("\nNo findings to debug.")
            return self.project_state

        self.project_state["debugging_status"] = "running"

        try:
            print("\n========== STAGE 5: DEBUGGING ==========")

            report = self.debugging_agent.debug_implementation(
                requirements=self.project_state["requirements"],
                implementation=self.project_state["implementation"],
                testing_report=testing_report
            )

            self.project_state["debugging_report"] = report
            self.project_state["debugging_status"] = "completed"

            if report.get("fixes"):
                self.project_state["fix_status"] = "awaiting_approval"
            else:
                self.project_state["fix_status"] = "no_fixes"

            print("\nDebugging analysis completed.")
            print("Proposed fixes:", len(report.get("fixes", [])))

            return self.project_state

        except Exception as error:
            self.project_state["debugging_status"] = "failed"
            self.project_state["debugging_error"] = str(error)

            print(f"\nDebugging failed: {error}")
            raise

    def apply_fixes(self, approved: bool) -> dict:
        """
        Apply proposed fixes only after explicit user approval.
        Updates both the in-memory implementation and saved files.
        """

        if not self.project_state:
            raise RuntimeError("No project has been generated.")

        if self.project_state["status"] != "saved":
            raise RuntimeError("Project must be saved before applying fixes.")

        if self.project_state["fix_status"] != "awaiting_approval":
            raise RuntimeError(
                "There are no pending fixes awaiting approval."
            )

        if approved is not True:
            raise PermissionError(
                "Applying debugging fixes was not approved."
            )

        debugging_report = self.project_state["debugging_report"]
        fixes = debugging_report.get("fixes", [])

        if not fixes:
            raise ValueError("No fixes are available to apply.")

        try:
            print("\n========== STAGE 6: APPLYING APPROVED FIXES ==========")

            # First prepare the updated implementation in memory.
            updated_implementation = apply_approved_fixes(
                implementation=self.project_state["implementation"],
                debugging_report=debugging_report,
                approved=True
            )

            # Then update the actual generated project files.
            updated_files = update_generated_files(
                fixes=fixes,
                output_root=self.project_state["output_directory"],
                allowed_files=self.project_state["created_files"],
                approved=True
            )

            # Update the in-memory state only after disk updates succeed.
            self.project_state["implementation"] = updated_implementation

            self.project_state["updated_files"] = updated_files
            self.project_state["fix_status"] = "applied"

            # A new static review is now required.
            self.project_state["testing_status"] = "ready_for_rerun"

            print("\nApproved fixes applied successfully.")

            for file_path in updated_files:
                print("Updated:", file_path)

            return self.project_state

        except Exception as error:
            self.project_state["fix_status"] = "failed"
            self.project_state["fix_error"] = str(error)

            print(f"\nApplying fixes failed: {error}")
            raise
