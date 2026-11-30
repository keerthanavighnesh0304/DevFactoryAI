
from agents.base_agent import BaseAgent


class DesignAgent(BaseAgent):
    """
    Specialized agent responsible for designing
    software architecture based on requirements.
    """

    def __init__(self):
        super().__init__(
            name="Design Agent",
            role=(
                "You are a senior software architect. "
                "Your responsibility is to transform software "
                "requirements into a clear, maintainable "
                "and scalable software design."
            )
        )

    def design(self, requirements: str) -> str:
        """
        Generate a software design based on the SRS.
        """

        if not requirements.strip():
            raise ValueError("Requirements cannot be empty.")

        task = f"""
        Analyse the following Software Requirements Specification:

        {requirements}

        Based on these requirements, prepare a Software Design
        Document containing the following sections:

        1. Architecture Overview
           - Recommend a suitable architecture.
           - Explain why it fits the requirements.

        2. Technology Stack
           - Recommend frontend, backend and database technologies.
           - Explain the reason for each recommendation.
           - Clearly label these as recommendations, not confirmed choices.

        3. System Modules
           - Identify the major modules.
           - Explain the responsibility of each module.

        4. Component Design
           - Identify important components and their interactions.

        5. Database Design
           - Identify the main entities and their relationships.
           - Suggest important fields for each entity.

        6. Data Flow
           - Explain how data moves through the system.

        7. Proposed Project Structure
           - Provide a logical folder and file structure.

        8. Security Considerations
           - Identify relevant security measures.

        9. Design Decisions and Trade-offs
           - Explain important decisions and possible alternatives.

        10. Open Design Questions
            - Identify decisions that require stakeholder confirmation.

        Important rules:
        - Base the design on the supplied requirements.
        - Do not ignore functional or non-functional requirements.
        - Do not present technology recommendations as user decisions.
        - Do not invent confirmed requirements.
        - Explain design choices clearly.
        - Keep the design understandable to developers.
        """

        return self.run(task=task)
