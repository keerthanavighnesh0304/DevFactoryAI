
from orchestrator.workflow import SoftwareFactoryOrchestrator


# Create the Orchestrator
orchestrator = SoftwareFactoryOrchestrator()


# Provide a software idea
software_idea = """
Build a student attendance management system.

Teachers should be able to mark attendance.
Students should be able to view their attendance percentage.
Administrators should be able to manage student records.
"""


# Execute the complete workflow
result = orchestrator.run_workflow(software_idea)


# Display the final project state
print("\n========== FINAL PROJECT STATE ==========")

print("Project Status:", result["status"])

print("\nRequirements Generated:")
print(result["requirements"])

print("\nSoftware Design Generated:")
print(result["design"])
