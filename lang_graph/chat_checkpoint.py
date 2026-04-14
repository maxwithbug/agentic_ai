from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
# from langgraph.checkpoint import MemorySaver
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage

# new memory system
checkpointer = InMemorySaver()

llm = ChatOllama(
    model="qwen2.5:1.5b",
    base_url="http://localhost:11434",
)


class State(TypedDict):
    messages: Annotated[list, add_messages]


def chatbot(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# ✅ use checkpointer here
graph = graph_builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "user_1"}}

print(
    graph.invoke(
        {"messages": [HumanMessage(content="hey my name is suman")]}, config=config
    )
)
print(
    graph.invoke(
        {"messages": [HumanMessage(content="what is my name?")]}, config=config
    )
)
