from langchain_ollama import ChatOllama
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, MessagesState, END
from langgraph.checkpoint.memory import InMemorySaver

#chat model
model = ChatOllama(model = "llama3.2:3b", temperature=0.5)

#state
class ChatState(MessagesState):
    pass

def chat(state: ChatState):
    messages = []
    system_prompt = [SystemMessage(content="your are a conversational ai chatbot. Provide answer as person asked. an the last of response  must asked as he continue conversation.yes/no")]
    messages = system_prompt + state["messages"]
    response = model.invoke(messages)
    return {"messages": [AIMessage(content=response.content)]}

# builder

builder = StateGraph(ChatState)

#node
builder.add_node("chat_node", chat)

# edges
builder.add_edge(START,"chat_node")
builder.add_edge("chat_node", END)

#implementing persistence
checkpointer = InMemorySaver()
#graph
graph = builder.compile(checkpointer=checkpointer)

config1 = {"configurable":{"thread_id": "abc123"}}

while True:
    user_input = input("How can i assist you:   ")
    print("\nModel thinking ...")
    for chunk, metadata in graph.stream({"messages":[HumanMessage(content=user_input)]},stream_mode="messages", config=config1):
        if chunk.content:
            print(chunk.content, end="", flush=True)
    human = input("Do you want to continue converation...\n")
    if human.strip().lower() == "no":
        break

snapshot = graph.get_state(config=config1)
print(snapshot)
print(snapshot.values)#values:dict of messages and id. messages list of object. object.content.
print(snapshot.next)#specify next task
print(snapshot.config)#config
print(snapshot.created_at)#datetime

for history in graph.get_state_history(config=config1):
    print(history)




