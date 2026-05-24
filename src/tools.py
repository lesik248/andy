from langchain.tools import tool

@tool('get_tasks', description='Return all tasks', return_direct=False)
def get_tasks():
    return get_week_tasks()