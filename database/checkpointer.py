import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver


def get_checkpointer(db_path: str = "checkpoints.db") -> SqliteSaver:
    """Create a SQLite checkpointer that saves the workflow state after every step."""
    connection = sqlite3.connect(db_path, check_same_thread=False)
    return SqliteSaver(connection)


if __name__ == "__main__":
    get_checkpointer()
    print("Checkpointer is ready.")