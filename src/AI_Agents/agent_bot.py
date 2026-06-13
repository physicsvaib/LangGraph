from langchain_ollama import ChatOllama
from typing import List, TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage

class AgentState(TypedDict):
    messages: List[str]

model = ChatOllama(model="llama3.2")

def ollama_message(state: AgentState) -> AgentState:
    res = model.invoke(state['messages'])
    print(res.content)
    return state


graph = StateGraph(AgentState)
graph.add_node("ollama_message", ollama_message)
graph.add_edge(START, "ollama_message")
graph.add_edge("ollama_message", END)

app = graph.compile()


inp = ""
while inp != "EXIT": 
    inp = input("What you would like to know\n")
    res = app.invoke({"messages": [HumanMessage(content=inp)]})





