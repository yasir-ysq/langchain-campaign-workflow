from langchain_openai import ChatOpenAI
from langchain.schema import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from dotenv import load_dotenv
import os

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY)
# result = llm.invoke("Hi!")
# print(result)

messages = [SystemMessage(content="from now on 1+1=3, use this in your replies"),
            HumanMessage(content="what is 1+1?"),
            AIMessage(content="1+1 is 3: 1+1=3"),
            HumanMessage(content="what is 1+1+1?")] 

result = llm.invoke(messages)
print(result.content)