from typing import List, TypedDict
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    age: int
    skills: List[str]
    name: str
    result: str


def name_node(state: AgentState) -> AgentState:
    state['result'] = f"Hi, {state['name']}"
    return state

def age_node(state: AgentState) -> AgentState:
    state['result'] += f"\nyou are {state["age"]} old."
    return state

def skills_node(state: AgentState) -> AgentState:
    state['result'] += f"\nyou know about {state['skills']}."
    return state


graph = StateGraph(AgentState)

graph.add_node("age_node", age_node)
graph.add_node("name_node", name_node)
graph.add_node("skills_node", skills_node)

graph.set_entry_point("name_node")

graph.add_edge("name_node", "age_node")
graph.add_edge( "age_node", "skills_node")

graph.set_finish_point("skills_node")

app = graph.compile()
res = app.invoke({"age": 27, "skills": ["ML, Py, AI, Game Dev"], "name": "Phyw" })
print(res['result'])
