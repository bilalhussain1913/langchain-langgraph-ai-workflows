from langgraph.graph import START, StateGraph, END
from langchain_ollama import ChatOllama
from typing import TypedDict

model = ChatOllama(model="llama3.2:3b", temperature=0.5)

class ChatState(TypedDict):
    topic: str
    joke: str
    explaination: str

def joke_generator(state: ChatState):
    topic = state.get("topic")
    prompt = f"generate joke on topic: {topic}"
    response = model.invoke(prompt)
    return {"joke": response.content}

def explainer(state: ChatState):
    prompt = f"Explain the topic: {state.get("topic")}"
    response = model.invoke(prompt)
    return {"explaination": response.content}

builder = StateGraph(ChatState)
builder.add_node("joke_generator", joke_generator)
builder.add_node("explainer", explainer)
builder.add_edge(START,"joke_generator")
builder.add_edge(START, "explainer")
builder.add_edge("joke_generator", END)
builder.add_edge("explainer", END)

graph = builder.compile()
result = graph.invoke({"topic": "cricket"})
print(f"joke on topic {result.get("topic")} :  {result.get("joke")}")
print(f"explaination of  topic {result.get("topic")} :  {result.get("explaination")}")