
#Setup1 API keys for Groq and Tvaily 
import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")

#Setup2 LLM and tools
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

groq_llm = ChatGroq(model="llama-3.3-70b-versatile")

search_tool = TavilySearchResults(max_results=2)

#Setup3 AI agent with search tool functionality and add mongodb backend
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage
from langgraph.checkpoint.mongodb import MongoDBSaver
from pymongo import MongoClient

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
memory = MongoDBSaver(client)

system_prompt = """
    Act as a helpful assistant that can answer questions about anything from the internet.
"""
def get_response_from_ai_agent(query, allow_search, system_prompt, session_id):
    
    tools =[TavilySearchResults(max_results=2)] if allow_search else []
    agent = create_react_agent(
        model=groq_llm,
        tools=tools,
        prompt=system_prompt,
        checkpointer=memory
    )

    state = {"messages": [query[-1]]}
    config = {"configurable": {"thread_id": session_id}}
    response = agent.invoke(state, config)
    messages = response.get("messages")
    ai_message = [msg.content for msg in messages if isinstance(msg, AIMessage)]

    return ai_message[-1]