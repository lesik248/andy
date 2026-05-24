from config import Config
from ntn_crud import NtnCrud
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.agents.middleware import ModelFallbackMiddleware, ModelCallLimitMiddleware
from tools import get_tasks

agent = create_agent(
    model='google_genai:gemini-3.5-flash',
    tools=[get_tasks],
    system_prompt='You are a personal assistant like Andy Sachs from Devil wears Prada.',
    middleware=[
        ModelFallbackMiddleware(
            "gpt-5.4-mini",
        ),
        ModelCallLimitMiddleware(
            run_limit=3,
            exit_behavior="end",
        ),
    ]
)

response = agent.invoke({
    'messages': [
        HumanMessage('What was the goal of yesterday\'s tasks based on their titles?')
    ]
})
print(response['messages'][-1].content)