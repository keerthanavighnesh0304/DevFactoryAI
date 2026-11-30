
from orchestrator.workflow import SoftwareFactoryOrchestrator


software_idea = """
Build a simple student attendance management system.

Teachers should be able to mark attendance.
Students should be able to view their attendance percentage.
Administrators should be able to manage student records.
"""

# Initialize the Orchestrator
orchestrator = SoftwareFactoryOrchestrator()

# Generate the project
result = orchestrator.run_workflow(software_idea)

# Display the generated project summary
print("\n========== PROJECT PREVIEW ==========")

print("Project ID:", result["project_id"])
print("Current Status:", result["status"])
print("Output Directory:", result["output_directory"])

print("\nImplementation Summary:")
print(result["implementation"]["summary"])

print("\nProposed Files:")

for file in result["implementation"]["files"]:
    print("-", file["path"])

# Ask for approval
approval = input(
    "\nDo you approve creating these files? (y/n): "
)

if approval.strip().lower() == "y":

    result = orchestrator.save_project(approved=True)

    print("\nFinal Status:", result["status"])
    print("Total Files Created:", len(result["created_files"]))

else:
    print("\nProject was not saved.")
    print("No generated files were written to disk.")
