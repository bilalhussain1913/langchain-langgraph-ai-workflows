from langgraph.graph import START, StateGraph, END
from typing import TypedDict

class State(TypedDict):
    a: float
    b: float
    c: float 
    sum: float
    mul: float 
    div: float

def sum(state: State):
    a = state.get("a")
    b = state.get("b")
    return {"sum": a + b}

def mul(state: State):
    return {"mul": (state.get("sum")) * (state.get("c"))}

def div(state: State):
    return {"div": (state.get("sum")) / (state.get("c"))}

def conditional(state: State):
    if state.get("sum") <= 0:
        return 'div'
    else:
        return 'mul'

builder = StateGraph(State)

builder.add_node("sum", sum)
builder.add_node("div", div)
builder.add_node("mul", mul)

builder.add_edge(START,"sum")
builder.add_conditional_edges("sum", conditional)
builder.add_edge("div", END)
builder.add_edge("mul", END)

graph = builder.compile()

result = graph.invoke({"a": 5, "b": 10, "c": 15})
print(f"sum : {result.get('sum')}, mul:  {result.get('mul')}, sub :  {result.get('sub')}")
