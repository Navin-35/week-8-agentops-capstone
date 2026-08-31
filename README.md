# AgentOps

AgentOps is a multi-agent AI research and action system built with Google Gemini and LangGraph.

The system decomposes complex user requests into tasks, delegates work between specialized agents, uses external tools, maintains state and memory, performs analysis, and requires human approval before sensitive actions.

## Features

- Planning-based AI agent
- Multi-agent workflow
- Planner Agent
- Researcher Agent
- Analyst Agent
- Action Agent
- Tool selection
- Web search
- Calculator tool
- Shared agent state
- Persistent memory
- MCP server
- MCP tools and resources
- Permission management
- Authorization checks
- Human-in-the-loop approval
- Sensitive-action protection
- Error handling
- Logging
- FastAPI API

## Architecture

```text
User
 ↓
Orchestrator
 ↓
Planner
 ↓
Researcher
 ↓
MCP Tools
 ↓
Analyst
 ↓
Action Agent
 ↓
Permission Check
 ↓
Human Approval
 ↓
Execute / Reject
```

## Tech Stack

- Python
- LangChain
- LangGraph
- Google Gemini
- MCP
- FastAPI
- DDGS

## Installation

Clone the repository and create a virtual environment.

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

## Run

Terminal application:

```bash
python main.py
```

API:

```bash
uvicorn api:app --reload
```

API documentation:

```
http://127.0.0.1:8000/docs
```

## Security

- API keys are stored in environment variables and are not committed to the repository.
- Sensitive actions require human approval before execution.

## Project Structure

```text
app/
├── agents/
├── api/
├── mcp/
├── security/
├── tools/
├── workflow/
├── memory.py
├── state.py
└── config.py

main.py
api.py
requirements.txt
```

## Author

Navin Kumar