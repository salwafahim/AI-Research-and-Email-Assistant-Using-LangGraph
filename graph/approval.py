from langgraph.types import interrupt

from state import AgentState


def approval_node(state: AgentState) -> dict:
    """Pause the workflow and ask the human to approve the email."""
    decision = interrupt(
        {
            "email_draft": state["email_draft"],
            "question": "Approve sending this email? (yes/no)",
        }
    )
    if str(decision).strip().lower() in ("yes", "y", "approve", "approved"):
        return {"approval_status": "approved"}
    return {"approval_status": "rejected"}