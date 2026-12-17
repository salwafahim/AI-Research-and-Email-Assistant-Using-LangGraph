from pathlib import Path
from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel

from llm.gemini_client import get_llm
from state import AgentState

PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "supervisor_prompt.txt"
MAX_RETRIES = 2


class Route(BaseModel):
    """Routing decision made by the supervisor."""

    next_agent: Literal["research", "email", "finish"]


def supervisor_node(state: AgentState) -> dict:
    """Choose which agent should work next."""
    if state.get("retry_count", 0) >= MAX_RETRIES:
        return {"next_agent": "finish"}

    status = (
        f"User request: {state['user_request']}\n"
        f"Research results: {state.get('research_results') or 'none'}\n"
        f"Email draft: {state.get('email_draft') or 'none'}\n"
        f"Last error: {state.get('error') or 'none'}"
    )
    router = get_llm().with_structured_output(Route)
    decision = router.invoke(
        [
            SystemMessage(content=PROMPT_PATH.read_text(encoding="utf-8")),
            HumanMessage(content=status),
        ]
    )
    return {"next_agent": decision.next_agent}


if __name__ == "__main__":
    test_state = {"user_request": "Research LangGraph and write an email about it."}
    print(supervisor_node(test_state))