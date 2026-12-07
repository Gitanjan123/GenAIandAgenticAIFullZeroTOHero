import json
from llm import ask
from agent import run_agent          # Day 8 agent with get_order_status and calculate

MAX_ROUNDS = 4                        # safety limit, like MAX_STEPS

# ---------- Specialist agents ----------
def orders_agent(task: str) -> str:
    return run_agent(task)            # has tools, reads live order data


def billing_agent(task: str) -> str:
    return ask(
        task,
        system="You are a billing specialist. Explain refunds and charges clearly. "
               "Refunds take 5 to 7 business days. Never invent amounts.",
    )


def writer_agent(task: str) -> str:
    return ask(
        task,
        system="You are a customer email writer. Write a short, polite reply "
               "using ONLY the facts given in the task.",
    )


WORKERS = {
    "orders": orders_agent,
    "billing": billing_agent,
    "writer": writer_agent,
}

SUPERVISOR_PROMPT = """You are a supervisor managing these specialists:
- orders: looks up order status and delivery dates (has tools)
- billing: answers refund and charge questions
- writer: writes the final customer email from facts already gathered

Given the customer request and the work done so far, choose the next step.
Return only JSON: {"next": "orders" | "billing" | "writer" | "FINISH", "task": "instruction for that specialist"}
Rules: use FINISH only after the writer has produced the final reply."""


def supervisor_decide(request: str, notes: list[str]) -> dict:
    prompt = (f"{SUPERVISOR_PROMPT}\n\nCustomer request: {request}\n"
              f"Work so far: {notes if notes else 'nothing yet'}")
    raw = ask(prompt, temperature=0).strip().removeprefix("```json").removesuffix("```").strip()
    try:
        decision = json.loads(raw)
    except json.JSONDecodeError:
        return {"next": "FINISH", "task": ""}        # fallback: never trust model output blindly
    if decision.get("next") not in (*WORKERS, "FINISH"):
        return {"next": "FINISH", "task": ""}
    return decision


def run(request: str) -> str:
    notes: list[str] = []
    for round_no in range(1, MAX_ROUNDS + 1):
        decision = supervisor_decide(request, notes)
        print(f"[round {round_no}] supervisor -> {decision['next']}: {decision.get('task', '')[:70]}")
        if decision["next"] == "FINISH":
            break
        result = WORKERS[decision["next"]](decision["task"])
        notes.append(f"{decision['next']}: {result}")
    return notes[-1] if notes else "Sorry, I could not handle that request."


if __name__ == "__main__":
    print(run("My order A101 hasn't arrived. When will it come, and how long would a refund take? "
              "Write me a short reply email."))