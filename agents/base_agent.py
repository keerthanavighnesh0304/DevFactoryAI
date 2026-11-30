
from core.gemini_client import generate_response


class BaseAgent:
    """
    Common blueprint for all specialized agents.
    """

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    def run(
        self,
        task: str,
        context: str = "",
        response_mime_type: str = "text/plain"
    ) -> str:
        """
        Execute a task using this agent's role.
        """

        prompt = f"""
        Agent Name: {self.name}

        Your Responsibility:
        {self.role}

        Additional Context:
        {context}

        Task:
        {task}

        Complete the task according to your responsibility.
        """

        print(f"\n[{self.name}] Working on the task...")

        response = generate_response(
            prompt=prompt,
            system_instruction=(
                f"You are {self.name}, an expert AI agent. "
                f"Your role is: {self.role}"
            ),
            response_mime_type=response_mime_type
        )

        return response
