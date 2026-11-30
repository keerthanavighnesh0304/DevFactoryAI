
from orchestrator.workflow import SoftwareFactoryOrchestrator


software_idea = """
Build a simple student attendance management system.

Teachers should be able to mark attendance.
Students should be able to view their attendance percentage.
Administrators should be able to manage student records.
"""

# Create the Orchestrator
orchestrator = SoftwareFactoryOrchestrator()

# Execute all three stages
result = orchestrator.run_workflow(software_idea)


# Display the final project state
print("\n========== FINAL PROJECT SUMMARY ==========")

print("Project Status:", result["status"])

print("\n========== GENERATED IMPLEMENTATION ==========")

print("Summary:")
print(result["implementation"]["summary"])

print("\nGenerated Files:")

for file in result["implementation"]["files"]:
    print("\nFile:", file["path"])
    print("Content:")
    print(file["content"])

print("\n========== ALL STAGES COMPLETED ==========")
