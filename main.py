import uuid

from langgraph.types import Command

from database.checkpointer import get_checkpointer
from graph.workflow import build_graph


def ask_approval(graph, config, result):
    """Keep asking the human until no approval is pending."""
    while "__interrupt__" in result:
        print("\n--- EMAIL WAITING FOR APPROVAL ---")
        print(result["__interrupt__"][0].value["email_draft"])
        answer = input("\nApprove sending? (yes/no): ")
        result = graph.invoke(Command(resume=answer), config)
    return result


def show_result(result):
    """Print the final outputs."""
    print("\n=== RESULT ===")
    if result.get("research_results"):
        print("Research:\n", result["research_results"])
    if result.get("email_draft"):
        print("\nEmail draft:\n", result["email_draft"])
    print("\nApproval status:", result.get("approval_status") or "not needed")
    if result.get("approval_status") == "approved" and result.get("messages"):
        print("Send result:", result["messages"][-1].content)
    if result.get("error"):
        print("Last error:", result["error"])


def main():
    graph = build_graph(get_checkpointer())
    thread_id = input("Thread id (leave empty for a new task): ").strip()

    if thread_id:
        config = {"configurable": {"thread_id": thread_id}, "recursion_limit": 20}
        if graph.get_state(config).next:
            print("Resuming the saved workflow...")
            result = ask_approval(graph, config, graph.invoke(None, config))
            show_result(result)
        else:
            print("No unfinished workflow found for this thread id.")
        return

    thread_id = str(uuid.uuid4())[:8]
    config = {"configurable": {"thread_id": thread_id}, "recursion_limit": 20}
    print("Thread id (note it to resume later):", thread_id)
    request = input("Your request: ")
    result = graph.invoke({"user_request": request, "messages": [], "retry_count": 0}, config)
    result = ask_approval(graph, config, result)
    show_result(result)


if __name__ == "__main__":
    main()