# AI Research & Email Assistant (LangGraph, Human-in-the-Loop)

A multi-agent system built with LangGraph. A Supervisor agent routes each request to a Research agent (web search) or an Email agent (Gmail). Sending an email always needs human approval, and SQLite checkpoints let an interrupted workflow resume.

## Team

| Member | Responsibility |
|---|---|
| [Member 1] | Project structure, configuration, Gemini client, Supervisor agent, Research agent and prompts | 
| [Member 2] | Email agent, web search tool, Gmail tool and prompt |
| [Member 3] | State schema, routing, approval, workflow graph, SQLite checkpointer, main entry point |

## Features

- Supervisor agent with dynamic routing to the Research and Email agents
- Custom shared state schema
- Research agent with Tavily web search
- Email agent that drafts emails and requests the `send_email` tool
- Human approval interrupt before the Gmail send tool runs
- SQLite checkpointing so an interrupted run resumes from the saved step

## Workflow

```text
User request -> Supervisor -> Research Agent -> Supervisor
                           -> Email Agent -> Human Approval -> send_email (Gmail) -> Supervisor
                           -> Final answer
SQLite saves the state after every step.
```

## Project structure

```text
agents/     supervisor, research agent, email agent
llm/        Gemini client
tools/      web search and Gmail tools
graph/      routing, approval and workflow
database/   SQLite checkpointer
config/     settings loaded from .env
prompts/    system prompts for each agent
state.py    shared state schema
main.py     entry point
```

## Setup

1. Create and activate a virtual environment, then install the packages:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

2. Create a `.env` file in the project root:

```text
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
TAVILY_API_KEY=your_tavily_api_key
```

3. Create a Google Cloud project, enable the Gmail API, add your Gmail as a test user, create a **Desktop app** OAuth client, download it as `credentials.json` and place it in the project root.

4. Sign in to Gmail once. This creates `token.json`:

```powershell
python -m tools.gmail_tool
```

`.env`, `credentials.json`, `token.json` and `checkpoints.db` are listed in `.gitignore` and are never pushed to GitHub.

## Run

```powershell
python main.py
```

- Leave the thread id empty to start a new task. The new thread id is printed, so note it.
- Type `yes` at the approval prompt to send the email, or `no` to cancel it.
- To resume an interrupted run, start `python main.py` again and enter the saved thread id.

## Example requests

- Research only: `Research what LangGraph is.`
- Email only: `Draft a short email to my teacher asking for a one day extension. Sign it as [your name].`
- Research and email: `Research what LangGraph is. Then write a short professional email to my teacher summarizing it, using only facts from the research. Sign it as [your name]. Send the email to your_email@gmail.com`

## Tests we ran

| Scenario | Result |
|---|---|
| Research only | Summary with sources, no approval needed |
| Email draft only | Draft shown, no approval needed |
| Research and email | Approval requested, email sent only after `yes` |
| Approval rejected | Email not sent |
| Interrupt and resume | Workflow resumed from the saved SQLite checkpoint using the same thread id |

## Limitations

- The language model can make mistakes, and web search can return results about a different person with the same name. Always read the draft and check the sources before approving an email.
- Google may limit Gemini usage or return a temporary 503 error when demand is high.
- In Google Cloud testing mode the Gmail login can expire after about 7 days. Delete `token.json` and sign in again if sending fails.
