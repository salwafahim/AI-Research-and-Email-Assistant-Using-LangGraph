from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode

from agents.email_agent import email_node
from agents.research_agent import research_node
from agents.supervisor import supervisor_node
from graph.approval import approval_node
from graph.routing import route_after_approval, route_after_email, route_from_supervisor
from state import AgentState
from tools.gmail_tool import send_email


def build_graph(checkpointer):
    """Connect all nodes into the multi-agent workflow."""
    builder = StateGraph(AgentState)
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("research", research_node)
    builder.add_node("email", email_node)
    builder.add_node("approval", approval_node)
    builder.add_node("send", ToolNode([send_email]))

    builder.add_edge(START, "supervisor")
    builder.add_conditional_edges(
        "supervisor",
        route_from_supervisor,
        {"research": "research", "email": "email", "finish": END},
    )
    builder.add_edge("research", "supervisor")
    builder.add_conditional_edges(
        "email", route_after_email, {"approval": "approval", "supervisor": "supervisor"}
    )
    builder.add_conditional_edges(
        "approval", route_after_approval, {"send": "send", "end": END}
    )
    builder.add_edge("send", "supervisor")
    return builder.compile(checkpointer=checkpointer)