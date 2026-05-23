from dotenv import load_dotenv
import os

class Config:
    def __init__(self):
        load_dotenv()
        self.notion_api_key = os.getenv('NOTION_API_KEY')
        self.tasks_db_id = os.getenv('TASKS_DB_ID')

    def get_notion_api_key(self):
        return self.notion_api_key
    
    def get_tasks_db_id(self):
        return self.tasks_db_id
        
