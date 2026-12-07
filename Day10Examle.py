from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):          # the "form"
    employee: str
    amount: int
    status: str
    message: str


def check_amount(state: State) -> dict:          # desk 1
    return {"status": "checked"}


def auto_approve(state: State) -> dict:          # desk 2a
    return {"status": "approved"}


def manager_review(state: State) -> dict:        # desk 2b
    return {"status": "sent to manager"}


def notify(state: State) -> dict:                # desk 3
    return {"message": f"Hi {state['employee']}, your claim of Rs.{state['amount']} is {state['status']}."}


def route(state: State) -> str:                  # the conditional edge's rule
    return "auto_approve" if state["amount"] <= 1000 else "manager_review"


graph = StateGraph(State)
graph.add_node("check_amount", check_amount)
graph.add_node("auto_approve", auto_approve)
graph.add_node("manager_review", manager_review)
graph.add_node("notify", notify)

graph.add_edge(START, "check_amount")
graph.add_conditional_edges(
    "check_amount", route,
    {"auto_approve": "auto_approve", "manager_review": "manager_review"},
)
graph.add_edge("auto_approve", "notify")
graph.add_edge("manager_review", "notify")
graph.add_edge("notify", END)

app = graph.compile()

if __name__ == "__main__":
    for amount in (500, 5000):
        print(f"\n=== Claim of Rs.{amount} ===")
        for form in app.stream(
            {"employee": "Ravi", "amount": amount, "status": "new", "message": ""},
            stream_mode="values",          # prints the whole form after each desk
        ):
            print(form)