from typing import TypedDict, List
from langgraph.graph import StateGraph
from functools import reduce
import operator

class AgentState(TypedDict):
    name: str
    values: List[int]
    op: str
    result: str


def process_values(state: AgentState) -> AgentState:
    """
    This is used for processing and getting values for a simple state
    """
    print(state)
    value = 0

    if state['op'] == '+':
        value = reduce(operator.add, state['values'], 0)
    else:
        value = reduce(operator.mul, state['values'], 1)

    state["result"] = f"Hi {state['name']}\n, your sum is {value}"
    
    print(state)
    return state

graph = StateGraph(AgentState)

graph.add_node("process_value", process_values)
graph.set_entry_point("process_value")
graph.set_finish_point("process_value")

app = graph.compile()

res = app.invoke({"name": "Phyw", "values": [5,10,15,20], "op": "*"})
print(res['result'])
