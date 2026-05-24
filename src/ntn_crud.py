from config import Config
from notion_client import Client

class NtnCrud:
    def __init__(self, config: Config):
        self.client = Client(auth=config.get_notion_api_key())
        self.tasks_db_id = config.get_tasks_db_id()

    def _get_tasks_db(self):
        try: 
            new_id = self.client.databases.retrieve(database_id=self.tasks_db_id)["data_sources"][0]["id"]
            pages = self.client.data_sources.query(data_source_id=new_id)["results"]
            return pages
        
        except Exception as e:
            print('Exception:', e)
    
    def get_tasks(self):
        return [task['properties'] for task in self._get_tasks_db()]