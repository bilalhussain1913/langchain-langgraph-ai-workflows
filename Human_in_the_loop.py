from langchain_ollama import ChatOllama
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, MessagesState, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

#chat model
model = ChatOllama(model = "llama3.2:3b", temperature=0.5)

#state
class ChatState(MessagesState):
    pass

def chat(state: ChatState):
    decision = interrupt({"node":"chat_node","message":f"are you sure to ask {state['messages'][-1].content} from the model.\nyes/no    :"})
    if decision["approval"].strip().lower() == "no":
        return {"messages":[HumanMessage(content=f"permission not granted to asked {state['messages'][-1].content} from the model")]}
    else:
        print("Model thinking...")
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

user_input = input("how can i help you:   ")
result = graph.invoke({"messages":[HumanMessage(content=user_input)]},config=config1)
while result.get("__interrupt__"):
    pending_interrupt = result["__interrupt__"]
    resume_values = {}
    for intr in pending_interrupt:
        intr_value= intr.value
        intr_id = intr.id
        user_res = input(intr_value["message"])
        resume_values[intr_id] = {"approval":user_res}
    result = graph.invoke(Command(resume=resume_values),config=config1)
print(result["messages"][-1].content)


        




