
from agents.base_agent import BaseAgent


class RequirementsAgent(BaseAgent):
    """
    Specialized agent responsible for analysing
    software ideas and identifying requirements.
    """

    def __init__(self):
        super().__init__(
            name="Requirements Agent",
            role=(
                "You are an expert software requirements analyst. "
                "Your responsibility is to analyse software ideas, "
                "identify stakeholder needs, and prepare a clear "
                "Software Requirements Specification."
            )
        )

    def analyze(self, software_idea: str) -> str:
        """
        Analyse a software idea and return organized requirements.
        """

        if not software_idea.strip():
            raise ValueError("Software idea cannot be empty.")

        task = f"""
        Analyse the following software idea:

        {software_idea}

        Prepare a structured requirements analysis using
        these sections:

        1. Project Overview
        2. Stakeholders and User Roles
        3. Functional Requirements
        4. Non-Functional Requirements
        5. Explicit Requirements
        6. Inferred Requirements
        7. Assumptions Requiring Confirmation
        8. Open Questions for the Stakeholders

        Important rules:
        - Give each functional requirement an ID (FR1, FR2, etc.).
        - Give each non-functional requirement an ID (NFR1, NFR2, etc.).
        - Clearly distinguish explicit requirements from inferred ones.
        - Do not present assumptions as confirmed facts.
        - Do not invent numerical performance targets.
        - If information is missing, mention that it needs clarification.
        - Keep the output clear enough for a Design Agent
          to use in the next development stage.
        """

        return self.run(task=task)
