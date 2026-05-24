from config import Config
from notion_client import Client

config = Config()

class NtnCrud:
    def __init__(self):
        self.client = Client(auth=config.get_notion_api_key())
        self.tasks_db_id = config.get_tasks_db_id()

    def _get_tasks_db(self):
        try: 
            new_id = self.client.databases.retrieve(database_id=self.tasks_db_id)["data_sources"][0]["id"]
            pages = self.client.data_sources.query(data_source_id=new_id)["results"]
            return pages
        
        except Exception as e:
            print('Exception:', e)
    
    @staticmethod
    def matches(task, prop, val):
        match prop:
            case 'Status':
                return properties['Status']['select']['name'] == val
            case 'Date':
                return properties['Date']['date']['start'] == val
            case _:
                return Exception('Unknown property used for filtering.', prop)

    def get_tasks(self, **filters):
        all_tasks = self._get_tasks_db()
        return [task for task in all_tasks if all(self.matches(task, k, v) for k, v in filters.items())]