
from agents.requirements_agent import RequirementsAgent


# Create the Requirements Agent
requirements_agent = RequirementsAgent()

# Provide a software idea
software_idea = """
Build a student attendance management system.

Teachers should be able to mark attendance.
Students should be able to view their attendance percentage.
Administrators should be able to manage student records.
"""

# Execute requirements analysis
result = requirements_agent.analyze(software_idea)

# Display the result
print("\n========== REQUIREMENTS ANALYSIS ==========\n")
print(result)
