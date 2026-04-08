from langchain_ollama import ChatOllama
from dotenv import load_dotenv
load_dotenv()  # ✅ load first

import os
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

local_llm = ChatOllama(model="llama3.2")
cloud_llm = ChatOpenAI(
        model="openrouter/free",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        temperature=0,
        default_headers={"HTTP-Referer": "http://localhost", "X-Title": "MyApp"}
    )

@tool
def add_numbers(a:int, b:int):
    """it will return the sum of 2 numbers

    Args:
        a (int): _description_
        b (int): _description_
    """
    return a+b

@tool
def multiply_numbers(a:int, b:int):
    """it will return the product of 2 numbers

    Args:
        a (int): _description_
        b (int): _description_
    """
    return a*b


add_numbers.invoke({"a":12, "b":5})

agent = create_react_agent(
    model = cloud_llm,
    tools = [add_numbers,multiply_numbers],
    prompt="Use the add_numbers tool to calculate sum of 2 nos. Do not answer directly."
)

response = agent.invoke({"messages":[{"role" : "user", "content":"what is 2+3 "}]})
print(response)
print(response["messages"][-1].content)