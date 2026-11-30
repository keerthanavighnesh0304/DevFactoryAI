
from agents.requirements_agent import RequirementsAgent
from agents.design_agent import DesignAgent


software_idea = """
Build a student attendance management system.

Teachers should be able to mark attendance.
Students should be able to view their attendance percentage.
Administrators should be able to manage student records.
"""


# STEP 1: Requirements Agent
print("\n========== REQUIREMENTS AGENT ==========")

requirements_agent = RequirementsAgent()

requirements = requirements_agent.analyze(software_idea)

print(requirements)


# STEP 2: Design Agent
print("\n========== DESIGN AGENT ==========")

design_agent = DesignAgent()

design = design_agent.design(requirements)

print(design)


# STEP 3: Display completion
print("\n========== WORKFLOW COMPLETED ==========")
print("Requirements analysis and software design completed.")
