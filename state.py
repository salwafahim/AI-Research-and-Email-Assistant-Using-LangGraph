from typing import Annotated, TypedDict

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """Shared state passed between all nodes in the graph."""

    messages: Annotated[list[AnyMessage], add_messages]  # conversation history
    user_request: str      # original task from the user
    next_agent: str        # research, email or finish
    research_results: str  # summary from the Research Agent
    email_draft: str       # draft from the Email Agent
    approval_status: str   # pending, approved or rejected
    retry_count: int       # number of retries after errors
    error: str             # last error message


if __name__ == "__main__":
    print("State fields:", list(AgentState.__annotations__))