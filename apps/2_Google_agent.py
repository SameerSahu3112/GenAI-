from dotenv import load_dotenv
load_dotenv()

from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_groq import ChatGroq
from langchain.agents import create_agent

llm = ChatGroq(model="openai/gpt-oss-20b")
search = GoogleSerperAPIWrapper()

agent = create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="You Are A Agent and you can search on google"
)

while True:
    question = input("Enter Your Question (or type exit to quit): ")
    if question.lower() == "exit":
        break
    res = agent.invoke({
    "messages": [{"role": "user", "content": question}]
    })
    print("Ai: ",res["messages"][-1].content)
