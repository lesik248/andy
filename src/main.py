from config import Config
from notion_client import Client
import json

config = Config()

ntn_key = config.get_notion_api_key()
client = Client(auth=ntn_key)

def get_notion_database(db_id):
    try: 
        new_id = client.databases.retrieve(database_id=db_id)["data_sources"][0]["id"]
        pages = client.data_sources.query(data_source_id=new_id)["results"]
        print(pages[0]['properties'])
    
    except Exception as e:
        print('Exception:', e)

db_id = config.get_tasks_db_id()
get_notion_database(db_id)