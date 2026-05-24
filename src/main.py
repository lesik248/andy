from config import Config
from notion_client import Client

from langchain.agents import create_agent
from langchain.tools import tool

config = Config()

ntn_key = config.get_notion_api_key()
client = Client(auth=ntn_key)
db_id = config.get_tasks_db_id()

def get_notion_database():
    try: 
        new_id = client.databases.retrieve(database_id=db_id)["data_sources"][0]["id"]
        pages = client.data_sources.query(data_source_id=new_id)["results"]
        return pages
    
    except Exception as e:
        print('Exception:', e)

def get_week_tasks():
    return get_notion_database()

@tool('get_tasks', description='Return all tasks', return_direct=False)
def get_tasks():
    return get_week_tasks()

agent = create_agent(
    model = 'google_genai:gemini-2.5-flash',
    tools=[get_tasks],
    system_prompt='You are a helpful personal assistant who helps with time-management and pushes towards the right priorities.'
)

response = agent.invoke({
    'messages': [
        {'role': 'user', 'content': 'Pick a single task which is currently in Progress and create a to-do list for it'}
    ]
})
print(len(response['messages']))
print(response['messages'][-1].content)