from pathlib import Path

from langchain_core.messages import HumanMessage, SystemMessage

from llm.gemini_client import get_llm
from state import AgentState
from tools.gmail_tool import send_email

PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "email_prompt.txt"


def email_node(state: AgentState) -> dict:
    """Draft an email and, if the user asked to send it, request the send_email tool call."""
    request = (
        f"User request: {state['user_request']}\n"
        f"Research results: {state.get('research_results') or 'none'}"
    )
    try:
        response = get_llm().bind_tools([send_email]).invoke(
            [
                SystemMessage(content=PROMPT_PATH.read_text(encoding="utf-8")),
                HumanMessage(content=request),
            ]
        )
    except Exception as exc:
        return {"error": str(exc), "retry_count": state.get("retry_count", 0) + 1}

    if response.tool_calls:
        args = response.tool_calls[0]["args"]
        draft = (
            f"To: {args.get('to', '')}\n"
            f"Subject: {args.get('subject', '')}\n\n"
            f"{args.get('body', '')}"
        )
    else:
        draft = response.text

    return {
        "messages": [response],
        "email_draft": draft,
        "error": "",
        "retry_count": 0,
    }


if __name__ == "__main__":
    print("--- Test 1: draft only ---")
    print(email_node({"user_request": "Draft an email asking my teacher for an extension."}))

    print("\n--- Test 2: send request ---")
    result = email_node(
        {"user_request": "Write a short thank you email and send it to test@example.com"}
    )
    print(result["email_draft"])
    print("Tool call requested:", bool(result["messages"][-1].tool_calls))