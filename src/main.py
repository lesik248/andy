from config import Config
from ntn_crud import NtnCrud
from langchain.agents import create_agent

config = Config()
ntn_crud = NtnCrud(config)
print(ntn_crud.get_tasks())