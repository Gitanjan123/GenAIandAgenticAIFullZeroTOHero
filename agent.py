from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

MODEL = "gemini-2.5-flash"
MAX_STEPS = 5   # safety limit so the agent can't loop forever

# ---------- Tools (plain Python functions) ----------
ORDERS = {
    "A101": {"status": "Shipped", "eta": "26 Nov 2026"},
    "A102": {"status": "Processing", "eta": "30 Nov 2026"},
}

def get_order_status(order_id: str) -> dict:
    return ORDERS.get(order_id.upper(), {"error": "Order not found"})

def calculate(expression: str) -> dict:
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:           # basic input validation
        return {"error": "Invalid characters"}
    try:
        return {"result": eval(expression, {"__builtins__": {}})}
    except Exception as e:
        return {"error": str(e)}

TOOLS = {"get_order_status": get_order_status, "calculate": calculate}

# ---------- Tool descriptions for the model ----------
tool_spec = types.Tool(function_declarations=[
    types.FunctionDeclaration(
        name="get_order_status",
        description="Look up the status and delivery date of a customer order by its order ID.",
        parameters={
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Order ID like A101"}},
            "required": ["order_id"],
        },
    ),
    types.FunctionDeclaration(
        name="calculate",
        description="Evaluate a simple arithmetic expression such as (12*7)+5.",
        parameters={
            "type": "object",
            "properties": {"expression": {"type": "string", "description": "Arithmetic expression"}},
            "required": ["expression"],
        },
    ),
])

config = types.GenerateContentConfig(
    system_instruction=(
        "You are a customer support agent. Use tools when you need order data or math. "
        "Never guess an order status. If a tool returns an error, tell the user honestly."
    ),
    temperature=0,
    tools=[tool_spec],
)


# ---------- The agent loop ----------
def run_agent(user_message: str) -> str:
    contents = [types.Content(role="user", parts=[types.Part(text=user_message)])]

    for step in range(1, MAX_STEPS + 1):
        response = client.models.generate_content(model=MODEL, contents=contents, config=config)
        content = response.candidates[0].content
        calls = [p.function_call for p in content.parts if p.function_call]

        if not calls:                               # no tool needed -> final answer
            return response.text

        contents.append(content)                    # keep the model's request in history
        result_parts = []
        for call in calls:
            print(f"[step {step}] THINK -> call {call.name}({dict(call.args)})")
            fn = TOOLS.get(call.name)
            result = fn(**call.args) if fn else {"error": "Unknown tool"}
            print(f"[step {step}] OBSERVE -> {result}")
            result_parts.append(
                types.Part.from_function_response(name=call.name, response={"result": result})
            )
        contents.append(types.Content(role="user", parts=result_parts))

    return "Stopped: too many steps without a final answer."

RISKY = {"cancel_order"}

if call.name in RISKY:
    ok = input(f"Agent wants to run {call.name}({dict(call.args)}). Approve? (y/n): ")
    if ok.lower() != "y":
        result = {"error": "User denied this action"}
        
if __name__ == "__main__":
    while True:
        q = input("\nYou: ")
        if q.lower() in ("quit", "exit"):
            break
        print("Agent:", run_agent(q))