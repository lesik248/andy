from langchain.tools import tool
from ntn_crud import NtnCrud

ntn_crud = NtnCrud()

@tool('get_tasks', description='Return all tasks from a db based on filters or without them.', return_direct=False)
def get_tasks(status: str | None = None, date: str | None = None) -> str:
    """Return tasks filtered by date or/and status.
    Args:
          status: Task status to filter by (e.g., "Done", "In progress", "Ready to do").
          since: ISO date string (2026-05-10); only return tasks on or after this date.
    """
    return ntn_crud.get_tasks(status=status, date=date)