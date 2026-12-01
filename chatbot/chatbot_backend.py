from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.globals import set_debug, set_verbose
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver


load_dotenv(dotenv_path="../.env")

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


class ChatBotState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chatNode(state: ChatBotState) -> ChatBotState:
    messages = state['messages']
    response = llm.invoke(messages)
    return {"messages": [response]}

#checkpointer
checkpointer = InMemorySaver()
graph = StateGraph(ChatBotState)

graph.add_node("chatNode", chatNode)

graph.add_edge(START, "chatNode")
graph.add_edge("chatNode", END)

chatbot = graph.compile(checkpointer=checkpointer)
