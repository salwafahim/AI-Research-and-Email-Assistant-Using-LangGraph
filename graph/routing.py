from state import AgentState


def route_from_supervisor(state: AgentState) -> str:
    """Return the next step chosen by the supervisor."""
    return state.get("next_agent", "finish")


def route_after_email(state: AgentState) -> str:
    """Go to approval if the email agent requested sending, else back to the supervisor."""
    messages = state.get("messages", [])
    if messages and getattr(messages[-1], "tool_calls", None):
        return "approval"
    return "supervisor"


def route_after_approval(state: AgentState) -> str:
    """Send the email only if the human approved it."""
    return "send" if state.get("approval_status") == "approved" else "end"