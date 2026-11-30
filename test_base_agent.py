
from agents.base_agent import BaseAgent


# Create a Requirements Agent
agent = BaseAgent(
    name="Requirements Agent",
    role=(
        "You are a software requirements analyst. "
        "Identify functional and non-functional requirements."
    )
)

# Give the agent a task
result = agent.run(
    task="Analyze the requirements for a student attendance management system."
)

print("\nAgent Response:")
print(result)

