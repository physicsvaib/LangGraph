from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    counter: int
    values: List[int]
    name: str
    result: str

def greet(state: AgentState) -> AgentState:
    state['result'] = f"Hi {state['name']}, how are you"
    state['counter'] = 0
    state['values'] = []
    return state

def random_num(state: AgentState) -> AgentState:
    state['counter'] += 1
    state['values'].append(1)
    return state

def decision_maker(state:AgentState) -> AgentState:
    if state['counter'] < 10:
        return "loop"
    else:
        return "exit"

graph = StateGraph(AgentState)

graph.add_node("greet", greet)
graph.add_node("random_num", random_num)

# graph.add_node("decision_maker", lambda x:x)

graph.add_edge(START, "greet")
graph.add_edge("greet", "random_num")
# graph.add_edge("random_num", "decision_maker")``

graph.add_conditional_edges(
    "random_num",
    decision_maker,
    {
        "loop": "random_num",
        "exit": END
    }    
)

app = graph.compile()

with open("graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

res = app.invoke({"name": "Phyw"})
print(res)

