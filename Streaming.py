from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from langgraph.graph import StateGraph, START, END, MessagesState
import asyncio
from langgraph.checkpoint.memory import InMemorySaver


llm = ChatOllama(model = "llama3.2:3b", temperature = 0.5)

#chatbot state

class ChatState(MessagesState):
    summary: str

def chat_node(state: ChatState):
    messages = []
    sys_message = [SystemMessage(content="Your are conversational ai chatbot. you do not have any memeroy if answer was found prevois conversation answer from them")]
    human_ = state["messages"]
    messages = sys_message + human_
    response = llm.invoke(messages).content
    return {"messages": [AIMessage(content=response)]}

#graph builder
builder = StateGraph(ChatState)

#add node
builder.add_node("chat_node", chat_node)

#add edge
builder.add_edge(START, "chat_node")
builder.add_edge("chat_node", END)

#graph
graph = builder.compile()

while True:
    user_input = input("What is in your mind:   ")
    print("Model thinking ...\n\n")
    for chunk, metadata in  graph.stream({"messages": [HumanMessage(content=user_input)]},stream_mode="messages"):
        if chunk.content:
            print(chunk.content, end="", flush=True)
    human = input("\nare you want to continue conversation yes/no: \n")
    if human.strip().lower() == "no":
        break












