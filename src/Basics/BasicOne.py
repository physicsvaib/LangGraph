from typing import TypedDict
from langgraph.graph import StateGraph


# use this to create graph mermaid image
def create_graph(graph):
    png_bytes = graph.get_graph().draw_mermaid_png()
    with open("graph.png", "wb") as f:
        f.write(png_bytes)


# create the state dict
class StateDict(TypedDict):
    message: str


# create a node function
def basic_node(state: StateDict) -> StateDict:
    state["message"] = f"Hey yo {state["message"]}, whats up"
    return state

def gamer_node(state: StateDict) -> StateDict:
    state["message"] = f"{state['message']}. What games do you play :D"
    return state


# create the StateGraph
graph = StateGraph(StateDict)


# connect start and end
graph.add_node("basic_one", basic_node)
graph.add_node("gamer_node", gamer_node)
graph.add_edge("basic_one", "gamer_node")

graph.set_entry_point("basic_one")
graph.set_finish_point("gamer_node")


# compile the graph
compliled_graph = graph.compile()


# get the image
create_graph(compliled_graph)


# run graph
res = compliled_graph.invoke({"message": "Gaben"})
print(res)
