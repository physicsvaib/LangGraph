from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class AgentState(TypedDict):
    val1: int
    val2: int
    op: str
    output: int

def add_node(state: AgentState) -> AgentState:
    state["output"] = state["val1"] + state["val2"]
    return state



def sub_node(state: AgentState) -> AgentState:
    state["output"] = state["val1"] - state["val2"]
    return state



def mul_node(state: AgentState) -> AgentState:
    state["output"] = state["val1"] * state["val2"]
    return state



def div_node(state: AgentState) -> AgentState:
    state["output"] = int(state["val1"] / state["val2"])
    return state


def router(state: AgentState) -> AgentState:
    match(state["op"]):
        case "+":
            return "add_op"
        case "-":
            return "sub_op"
        case "*":
            return "mul_op"
        case "/":
            return "div_op"

graph = StateGraph(AgentState)

graph.add_node("add_node", add_node)
graph.add_node("sub_node", sub_node)
graph.add_node("mul_node", mul_node)
graph.add_node("div_node", div_node)

# see carefully we dont have any of the usual return of state hence a literal router
graph.add_node("router", lambda state:state)

graph.add_edge(START, "router")

graph.add_conditional_edges("router", 
        router,
        {
            "add_op": "add_node",
            "sub_op": "sub_node",
            "mul_op": "mul_node",
            "div_op": "div_node"
        }
    )

graph.add_edge("add_node", END)
graph.add_edge("sub_node", END)
graph.add_edge("mul_node", END)
graph.add_edge("div_node", END)

app = graph.compile()

graph_bytes = app.get_graph().draw_mermaid_png()
with open("graph.png", "wb") as f:
    f.write(graph_bytes)


res = app.invoke({"val1": 10, "val2" : 2, "op": "/" })
print(res['output'])




