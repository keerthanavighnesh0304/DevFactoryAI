# DevFactoryAI – Agentic Software Development Factory

DevFactoryAI is an AI-powered software development factory that uses multiple specialized AI agents to transform software ideas into structured software projects.

The system coordinates different agents across the Software Development Life Cycle (SDLC), including requirements analysis, software design, code generation, static code review, and debugging.

## Features

- **Requirements Agent:** Converts user ideas into a Software Requirements Specification (SRS).
- **Design Agent:** Creates a Software Design Document (SDD) based on the requirements.
- **Developer Agent:** Generates project source files using Gemini structured JSON output.
- **Testing Agent:** Performs AI-based static code reviews, generates test cases, and identifies potential defects.
- **Debugging Agent:** Analyzes reported findings and proposes code corrections.
- **Human-in-the-loop approval:** Requires approval before saving generated files and applying proposed fixes.
- **Iterative review:** Supports repeated static reviews after approved corrections.
- **Secure file management:** Validates paths, prevents unsafe file access, and protects existing files from unintended overwrites.
- **Streamlit interface:** Provides an interactive interface for managing the software generation workflow.

## Architecture

DevFactoryAI follows a multi-agent architecture.

```text
User Software Idea
        |
        v
Requirements Agent
        |
        v
Design Agent
        |
        v
Developer Agent
        |
        v
Human Approval
        |
        v
Generated Project
        |
        v
Testing Agent
        |
        v
Debugging Agent
        |
        v
Human Approval
        |
        v
Apply Approved Fixes
        |
        v
Static Re-testing
        |
        +------> Further review if needed
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| AI model/API | Google Gemini API |
| AI SDK | Google Gen AI SDK |
| User interface | Streamlit |
| Configuration | python-dotenv |
| Version control | Git and GitHub |

## Project Structure

```text
DevFactoryAI/
│
├── agents/
│   ├── base_agent.py
│   ├── requirements_agent.py
│   ├── design_agent.py
│   ├── developer_agent.py
│   ├── testing_agent.py
│   └── debugging_agent.py
│
├── core/
│   ├── gemini_client.py
│   ├── file_manager.py
│   └── fix_manager.py
│
├── orchestrator/
│   └── workflow.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── test_*.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/keerthanavighnesh0304/DevFactoryAI.git
cd DevFactoryAI
```

### 2. Create a virtual environment

```powershell
python -m venv venv
```

### 3. Activate the environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own Gemini API key.

Never commit your `.env` file or expose API keys in source code or public repositories.

## Running DevFactoryAI

Start the Streamlit application:

```powershell
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

Enter a software idea to begin the agentic development workflow.

## Workflow

1. Enter a software idea.
2. The Requirements Agent generates the SRS.
3. The Design Agent generates the SDD.
4. The Developer Agent generates the implementation.
5. Review and approve the generated files.
6. The Testing Agent performs static code analysis and generates test cases.
7. The Debugging Agent proposes corrections for identified findings.
8. Review and approve proposed fixes.
9. Apply approved changes and run another static review.

## Testing

The repository includes tests for individual agents and workflow functionality.

Examples:

```powershell
python test_testing_agent.py
python test_debugging_agent.py
python test_fix_manager.py
python test_workflow_guards.py
python test_workflow_fix_cycle.py
python test_retesting_cycle.py
python test_update_generated_files.py
```

Note: The Testing Agent currently performs AI-based static code review and generates proposed test cases. It does not automatically execute the generated test cases against the generated application.

## Security Considerations

- API keys are stored in environment variables.
- Generated file paths are validated.
- Path traversal attempts are rejected.
- Existing generated files are protected against unintended overwrites.
- Human approval is required before applying generated changes.

## Demonstration Project

A Todo List application was generated using DevFactoryAI to demonstrate its software generation workflow.

The demonstration includes task creation, priority assignment, task deletion, input validation, and local storage persistence.

The Todo List application is an example generated project; DevFactoryAI itself is the main project.

## Future Improvements

- Automated execution of generated test cases.
- Improved detection and reduction of false-positive findings.
- Support for additional programming languages and frameworks.
- More advanced agent collaboration and workflow recovery.
- Integration with GitHub for generated project version control.

## Author

Keerthana Vighnesh

GitHub: https://github.com/keerthanavighnesh0304

Project Repository:
https://github.com/keerthanavighnesh0304/DevFactoryAI
