from typing import TypedDict
from langgraph.graph import StateGraph

class ComplimentState(TypedDict):
    name: str
    compliment: str


def compliment_node(val: ComplimentState) -> ComplimentState:
    val["compliment"] = f"Hi {val["name"]}, You know right what 10% mean, if so we push back by becoming better not retaliating but being better than this hole and then leave the hole"
    return val

state_graph = StateGraph(ComplimentState)

state_graph.add_node("compliment_node", compliment_node)
state_graph.set_entry_point("compliment_node")
state_graph.set_finish_point("compliment_node")

app = state_graph.compile()


res = app.invoke({"name": "Phyw"})
print(res['compliment'])


