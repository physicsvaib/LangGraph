from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    op1: str
    number1: int
    number2: int
    op2: str
    number3: int
    number4: int
    res1: int
    res2: int


def add_node1(state: AgentState) -> AgentState:
    state["res1"]  = state["number1"] + state["number2"]
    return state


def add_node2(state: AgentState) -> AgentState:
    state["res2"]  = state["number3"] + state["number4"]
    return state


def sub_node1(state: AgentState) -> AgentState:
    state["res1"]  = state["number1"] - state["number2"]
    return state


def sub_node2(state: AgentState) -> AgentState:
    state["res2"]  = state["number3"] + state["number4"]
    return state


def router1(state:AgentState) -> AgentState:
    if state["op1"] == "+":
        return "add1"
    else:
        return "sub1"


def router2(state:AgentState) -> AgentState:
    if state["op2"] == "+":
        return "add2"
    else:
        return "sub2"




graph = StateGraph(AgentState)

graph.add_node("add_node1", add_node1)
graph.add_node("add_node2", add_node2)
graph.add_node("sub_node1", sub_node1)
graph.add_node("sub_node2", sub_node2)

graph.add_node("router1", lambda state: state)
graph.add_node("router2", lambda x: x)

graph.add_conditional_edges(
    "router1",
    router1,
    {
        "add1": "add_node1",
        "sub1": "sub_node1"
    }
)

graph.add_conditional_edges(
    "router2",
    router2,
    {
        "add2": "add_node2",
        "sub2": "sub_node2"
    }
)

graph.add_edge(START, "router1")
graph.add_edge("add_node1", "router2")
graph.add_edge("sub_node1", "router2")
graph.add_edge("add_node2", END)
graph.add_edge("sub_node2", END)

app = graph.compile()

with open("graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())


initial_state = AgentState(number1 = 10, number2 = 5, op1 = "-", number3 = 7, number4 = 2, op2 = "+")

res = app.invoke(initial_state)
print(res)