from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage



llm = ChatOllama(
    model="qwen2.5:1.5b",  # same name you pulled
    base_url="http://localhost:11434",  # optional (default)
)


class state(TypedDict):
    messages: Annotated[list[str], add_messages]


# nodes
def chatbot(state: state) -> dict:
    response = llm.invoke(state["messages"])
    # response = llm.invoke(HumanMessage(content=state["messages"][-1]))
    return {"messages": [response]}
    # return {"messages": [response.content]}


# what actually happens when we run the graph
# state =  {messages ; ['hey there'] }
# node runs : chatbot(state :['hey there']) -> returns {"messages": ["Hello! How can I help you today? chatbot node"]}
# state =  {messages : ['hey there', 'Hello! How can I help you today? chatbot node']}
# it appending the new message to the existing messages in the state using the add_messages function defined in the state type. This allows us to keep track of the conversation history in the state as we run different nodes in the graph.


def sample_nodes(state: state) -> dict:
    print("\n\n\n we are inside the sample node", state)
    return {"messages": ["This is a sample node."]}


# creating the graph and adding the nodes to it
graph_builder = StateGraph(state)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("sample", sample_nodes)


# how the nodes are connected in the graph
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "sample")
graph_builder.add_edge("sample", END)

# building the graph
graph = graph_builder.compile()
updated_state = graph.invoke(input={"messages": ["hey there my name is suman "]})
print("\n\n\n final state after running the graph", updated_state)
