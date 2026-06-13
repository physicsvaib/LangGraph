from typing import List, TypedDict
from langgraph.graph import StateGraph, START, END
from random import randint

class AgentState(TypedDict):
    lower: int
    upper: int
    actual_num: int
    guesses: List[int]
    last_guess: int
    feedback_is_high: bool

def set_actual_num(state: AgentState) -> AgentState:
    """Initializes state and set the guess number"""
    state['actual_num'] = randint(state['lower'], state['upper'])
    state['last_guess'] = -1
    state['feedback_is_high'] = True
    state['guesses'] = []
    
    return state

def guess_node(state: AgentState) -> AgentState:
    """this makes a guess"""
    print(state)
    if state['feedback_is_high']:
        state['last_guess'] = randint(state['lower'],state['upper'])
    else:
        state['last_guess'] = randint(state['lower'], state['upper'])

    state['guesses'].append(state['last_guess'])
    return state

def check_if_correct(state: AgentState) -> AgentState:
    """checks if coorect and loop if not returning false if low and true if high"""
    print(state)
    if state['last_guess'] == state['actual_num']:
        return "done"
    elif state['last_guess'] < state['actual_num']:
        state['feedback_is_high'] = False
        return "less"
    else:
        state['feedback_is_high'] = True
        return "greater"


graph = StateGraph(AgentState)

graph.add_node("set_actual_num", set_actual_num)
graph.add_node("guess_node", guess_node)
# graph.add_node("check_if_correct", check_if_correct)

graph.add_edge(START, "set_actual_num")

graph.add_edge("set_actual_num", "guess_node")
# graph.add_edge("guess_node", "check_if_correct")


graph.add_conditional_edges(
    "guess_node",
    check_if_correct,
    {
        "done": END,
        "less": "guess_node",
        "greater": "guess_node"
    }
)


app = graph.compile()

with open("graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())


res = app.invoke({"lower": -5, "upper": 5})
print(res)

