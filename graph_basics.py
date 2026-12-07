from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    message: str
    category: str
    reply: str


def classify(state: State) -> dict:
    m = state["message"].lower()
    if "charge" in m or "refund" in m:
        return {"category": "billing"}
    if "crash" in m or "error" in m:
        return {"category": "technical"}
    return {"category": "general"}


def billing(state: State) -> dict:
    return {"reply": "Billing team: we will check your charges."}


def technical(state: State) -> dict:
    return {"reply": "Tech team: please send the error details."}


def general(state: State) -> dict:
    return {"reply": "Support: happy to help."}


def pick_route(state: State) -> str:
    return state["category"]


graph = StateGraph(State)
graph.add_node("classify", classify)
graph.add_node("billing", billing)
graph.add_node("technical", technical)
graph.add_node("general", general)

graph.add_edge(START, "classify")
graph.add_conditional_edges(
    "classify", pick_route,
    {"billing": "billing", "technical": "technical", "general": "general"},
)
for name in ("billing", "technical", "general"):
    graph.add_edge(name, END)

app = graph.compile()

if __name__ == "__main__":
    for m in ["I was charged twice", "The app crashes on login", "Office hours?"]:
        print(app.invoke({"message": m}))