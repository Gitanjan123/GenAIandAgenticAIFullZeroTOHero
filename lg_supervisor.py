from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from multi_agent import supervisor_decide, WORKERS, MAX_ROUNDS


class State(TypedDict):
    request: str
    notes: list[str]
    next: str
    task: str
    rounds: int


def supervisor(state: State) -> dict:
    decision = supervisor_decide(state["request"], state["notes"])
    rounds = state["rounds"] + 1
    nxt = "FINISH" if rounds > MAX_ROUNDS else decision["next"]
    return {"next": nxt, "task": decision.get("task", ""), "rounds": rounds}


def make_worker(name: str):
    def node(state: State) -> dict:
        result = WORKERS[name](state["task"])
        return {"notes": state["notes"] + [f"{name}: {result}"]}
    return node


def route(state: State) -> str:
    return END if state["next"] == "FINISH" else state["next"]


graph = StateGraph(State)
graph.add_node("supervisor", supervisor)
for name in WORKERS:
    graph.add_node(name, make_worker(name))
    graph.add_edge(name, "supervisor")             # every worker reports back

graph.add_edge(START, "supervisor")
graph.add_conditional_edges("supervisor", route)   # pick a worker, or finish
app = graph.compile()

if __name__ == "__main__":
    out = app.invoke({
        "request": "Order A101: when will it arrive, and how long would a refund take? Write a short reply email.",
        "notes": [], "next": "", "task": "", "rounds": 0,
    })
    print(out["notes"][-1])