# DevFactoryAI – Agentic Software Development Factory

**An AI-powered, multi-agent system that transforms software ideas into structured, reviewable software projects.**

DevFactoryAI is an agentic software development factory built using Python, Streamlit, and Google's Gemini API. It coordinates specialized AI agents across key stages of the Software Development Life Cycle (SDLC), from requirements analysis to code generation, static code review, and debugging.

Rather than relying on a single AI assistant, DevFactoryAI divides software development responsibilities among five specialized agents, coordinated through a central workflow orchestrator.

## Overview

The system accepts a software idea from the user and guides it through a structured development workflow:

1. Convert the idea into a Software Requirements Specification (SRS).
2. Generate a Software Design Document (SDD).
3. Generate project source code.
4. Perform AI-based static code review and generate test cases.
5. Analyze findings and propose code fixes.

**Human approval is required before generated files are saved and before proposed fixes are applied.** This keeps the development process reviewable and gives the user control over code changes.

## Key Features

- **Multi-agent architecture:** Five specialized agents collaborate across the software development lifecycle.
- **Structured code generation:** Developer Agent uses Gemini's structured JSON output to generate project files.
- **Human-in-the-loop workflow:** Approval checkpoints before saving generated files and applying fixes.
- **AI-based static code review:** Identifies potential defects and generates relevant test cases.
- **Iterative debugging:** Supports repeated review and fix cycles.
- **File safety:** Workspace restrictions and safeguards help prevent unauthorized file access and accidental overwrites.
- **Streamlit interface:** Provides an interactive interface for running the development workflow.

## The Five Specialized Agents

| Agent | Responsibility |
|---|---|
| Requirements Agent | Converts user ideas into a Software Requirements Specification (SRS). |
| Design Agent | Creates a Software Design Document (SDD) based on the requirements. |
| Developer Agent | Generates project source files using structured JSON output. |
| Testing Agent | Performs AI-based static code reviews, identifies potential defects, and generates test cases. |
| Debugging Agent | Analyzes reported findings and proposes code fixes. |

## System Architecture

The central workflow orchestrator coordinates the agents and manages the movement of information between development stages.

```mermaid
flowchart TD
    A[User Software Idea] --> B[Requirements Agent]
    B --> C[SRS Document]
    C --> D[Design Agent]
    D --> E[SDD Document]
    E --> F[Developer Agent]
    F --> G[Generated Source Files]
    G --> H{User Approval}
    H -->|Approved| I[Save Project Files]
    H -->|Rejected| F
    I --> J[Testing Agent]
    J --> K[Static Review Findings and Test Cases]
    K --> L[Debugging Agent]
    L --> M[Proposed Code Fixes]
    M --> N{User Approval}
    N -->|Approved| O[Apply Fixes]
    N -->|Rejected| J
    O --> P[Static Re-review]
    P --> Q{Further Findings?}
    Q -->|Yes| L
    Q -->|No| R[Reviewed Project]
```

## Workflow

### 1. Requirements Analysis
The Requirements Agent interprets the user's software idea and generates an SRS containing the functional and non-functional requirements.

### 2. Software Design
The Design Agent uses the requirements to prepare an SDD describing the proposed architecture and design decisions.

### 3. Code Generation
The Developer Agent generates the project's source files in a structured format. Generated files are presented for user approval before being saved.

### 4. Static Code Review
The Testing Agent reviews the generated source code, identifies potential issues, and generates test cases. This stage uses AI-based static analysis; generated test cases are not automatically executed.

### 5. Debugging and Iterative Improvement
The Debugging Agent analyzes review findings and proposes changes. The user must approve proposed fixes before they are applied. The updated files can then go through another static review cycle.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| AI Model | Google Gemini |
| AI Integration | Google GenAI SDK |
| User Interface | Streamlit |
| Environment Configuration | python-dotenv |
| Development Tools | VS Code, Git, GitHub |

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
├── generated_projects/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*Note: `generated_projects/` is used for locally generated projects and is excluded from Git tracking.*

## Getting Started

### Prerequisites

- Python 3.10 or later
- A Google Gemini API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/keerthanavighnesh0304/DevFactoryAI.git
cd DevFactoryAI
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never commit your actual `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access DevFactoryAI.

## Testing

The project includes individual and integration-oriented test scripts for validating agent behavior, workflow controls, file operations, and iterative review cycles.

Examples:

```bash
python test_developer_agent.py
python test_testing_agent.py
python test_debugging_agent.py
python test_workflow_guards.py
python test_workflow_fix_cycle.py
python test_retesting_cycle.py
```

The tests cover areas such as:

- Structured code generation
- Agent functionality
- Workflow approval safeguards
- Fix approval and application
- Iterative static review cycles

**Important:** AI-generated test cases are produced as review artifacts; this implementation does not automatically execute those generated test cases against the generated application.

## Security and Safety Considerations

DevFactoryAI incorporates safeguards to make generated code workflows more controlled:

- **Workspace restrictions:** File operations are restricted to the designated workspace.
- **Overwrite protection:** Existing files are protected against accidental overwrites during file creation.
- **Approval checkpoints:** Users review generated files and proposed fixes before changes are applied.
- **Environment variable protection:** API credentials are stored in `.env`, which is excluded from Git tracking.
- **Controlled file updates:** Fixes are handled through the file management workflow rather than being applied without approval.

These safeguards reduce common risks, but they do not replace a comprehensive security audit or sandboxed execution environment.

## Demonstration Project

A Todo List application was used to demonstrate the software factory workflow.

The generated application includes:

- Task creation and deletion
- Task priority selection (Low, Medium, High)
- Local storage persistence
- Input validation

The demo illustrates how DevFactoryAI can take a software idea through requirements, design, code generation, review, and iterative improvement.

## Future Enhancements

Potential directions for extending the system include:

- Automated execution of generated test cases in a sandbox.
- Integration with version control workflows.
- More specialized agents for documentation and deployment.
- Support for additional programming languages and frameworks.
- Improved observability and agent execution tracing.
- More advanced security analysis.

## Author

**Keerthana Vighnesh**

Integrated M.Sc. Software Systems  
Coimbatore Institute of Technology

GitHub: [keerthanavighnesh0304](https://github.com/keerthanavighnesh0304)

---

*DevFactoryAI – Exploring collaborative AI agents for the future of software development.*