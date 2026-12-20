from pathlib import Path

from langchain_core.messages import HumanMessage, SystemMessage

from llm.gemini_client import get_llm
from state import AgentState
from tools.web_search import web_search

PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "research_prompt.txt"


def research_node(state: AgentState) -> dict:
    """Research the user's request and return a summary."""
    llm = get_llm().bind_tools([web_search])
    messages = [
        SystemMessage(content=PROMPT_PATH.read_text(encoding="utf-8")),
        HumanMessage(content=state["user_request"]),
    ]
    try:
        for _ in range(4):
            response = llm.invoke(messages)
            if not response.tool_calls:
                return {"research_results": response.text, "error": "", "retry_count": 0}
            messages.append(response)
            for call in response.tool_calls:
                messages.append(web_search.invoke(call))
        raise RuntimeError("Research did not finish within the step limit.")
    except Exception as exc:
        return {"error": str(exc), "retry_count": state.get("retry_count", 0) + 1}


if __name__ == "__main__":
    print(research_node({"user_request": "Research what LangGraph is."}))