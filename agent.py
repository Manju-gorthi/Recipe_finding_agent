from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage,AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from dotenv import load_dotenv
load_dotenv()
from websearch import web_search
from structure import Recipe
import concurrent.futures

class RecipeAgent:

    def __init__(self):
        self.format=Recipe
        self.system_prompt ="""
You are a personal chef. The user will give you a list of ingredients they have left over in their house.

Using the web search tool, search the web for recipes that can be made with the ingredients they have.

Return recipe suggestions and eventually the recipe instructions to the user, if requested.

Ask no follow up questions. Only return recipe suggestions and instructions.
"""
  
        self.config={"configurable": {"thread_id": "1"}}
        self.model=init_chat_model(model="gpt-5-nano",temperature=0.7,timeout=200, max_retries=1)
        self.agent=create_agent(
            model=self.model,
            tools=[web_search],
            system_prompt=self.system_prompt,
            checkpointer=InMemorySaver(),
            response_format=self.format
            
        )
    def get_recipe(self):
        response = self.agent.invoke(
            {
                "message": HumanMessage(
                    content="I have some leftover tomatoes, eggs, and rice. What can I make?"
                )
            },
            config=self.config
        )
        return response["messages"][-1].content
if __name__=="__main__":    agent=RecipeAgent()
print(agent.get_recipe())
