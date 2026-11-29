from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import START, StateGraph, MessagesState, END
from langgraph.checkpoint.memory import InMemorySaver

model = ChatOllama(model="llama3.2:3b", temperature=0.5)

class ChatState(MessagesState):
    pass

def chat(state: ChatState):
    messages = []
    sys_prompt = [SystemMessage(content="you are a conversational ai chatbot.")]
    messages = sys_prompt + state["messages"]
    response = model.invoke(messages)
    return {"messages": [AIMessage(content=response.content)]}

builder = StateGraph(ChatState)
builder.add_node("chat_node", chat)
builder.add_edge(START, "chat_node")
builder.add_edge("chat_node", END)

checkpointer = InMemorySaver()
graph = builder.compile(checkpointer=checkpointer)

initial_state = {"messages": [HumanMessage(content="who was the miss universe in 2010")]}
config1 = {"configurable":{"thread_id":"abc123"}}
print("Model thinking ...")
snapshot = graph.get_state(config=config1)
if snapshot.next:
    final_state = graph.invoke(None, config=config1)
else:
    final_state = graph.invoke(initial_state,config=config1)
print(final_state["messages"][-1].content)