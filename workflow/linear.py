from langgraph.graph import StateGraph, START, END
from typing import TypedDict

#state
class State(TypedDict):
    a: float
    b: float
    sum: float
    mul: float
    div: float

def sum(state: State):
    a = state.get("a")
    b = state.get("b")
    return {"sum": a + b}

def mul(state: State):
    return {"mul": state.get("a") * state.get("b")}

def div(state: State):
    return {"div": state.get("a") / state.get("b")}

builder = StateGraph(State)

builder.add_node("sum", sum)
builder.add_node("mul", mul)
builder.add_node("div", div)

builder.add_edge(START, "sum")
builder.add_edge("sum", "mul")
builder.add_edge("mul", "div")
builder.add_edge("div", END)

graph = builder.compile()
result = graph.invoke({"a": 5.0, "b": 4.5})
print(f"sum:  {result.get("sum")}")
print(f"mul:   {result.get("mul")}")
print(f"div:   {result.get("div")}")

    