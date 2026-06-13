

from typing import Union, List, TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from langchain_core.messages import AIMessage, HumanMessage

def write_to_file(message):
    with open("db.txt","w") as f:
        for line in message:
            if isinstance(line, HumanMessage):
                f.write(f"Human: {line.content}\n")
            elif isinstance(line, AIMessage):
                f.write(f"AI: {line.content}\n")
 

 
def read_from_file() -> str:
    with open("db.txt", "r") as f:
        old_data = f.read()
    return old_data


history = []

class AgentState(TypedDict):
    messages: List[Union[AIMessage, HumanMessage]]


llm = ChatOllama(model="llama3.2")


def chat(state: AgentState) -> AgentState:
    res = llm.invoke(state['messages'])
    state['messages'].append(AIMessage(content=res.content))
    # write_to_file(f'{AIMessage(content=inp)}')
    print(res.content)

    return state

graph = StateGraph(AgentState)
graph.add_node("chat", chat)
graph.add_edge(START, "chat")
graph.add_edge("chat", END)

app = graph.compile()

inp = ""


old_data = read_from_file()
history.append(old_data)

while inp != "EXIT":
    inp = input("\n\nWhat would you like to know about\n")
    history.append(HumanMessage(content=inp))
    res = app.invoke({"messages": history})
    write_to_file(res['messages'])
    # override history
    

