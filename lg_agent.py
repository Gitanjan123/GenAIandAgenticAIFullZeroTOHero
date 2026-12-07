from typing import Annotated, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

ORDERS = {
    "A101": {"status": "Shipped", "eta": "26 Nov 2026"},
    "A102": {"status": "Processing", "eta": "30 Nov 2026"},
}


@tool
def get_order_status(order_id: str) -> dict:
    """Look up the status and delivery date of a customer order by its order ID, like A101."""
    return ORDERS.get(order_id.upper(), {"error": "Order not found"})


@tool
def calculate(expression: str) -> dict:
    """Evaluate a simple arithmetic expression such as (12*7)+5."""
    if not set(expression) <= set("0123456789+-*/(). "):
        return {"error": "Invalid characters"}
    try:
        return {"result": eval(expression, {"__builtins__": {}})}
    except Exception as e:
        return {"error": str(e)}

@tool 
def return_order(order_id:str)->str:
    """Initiate a return request for a defective piece"""
    order=ORDERS.get(order_id.upper())

    if not order:
        return "order not found."
    if order["status"]!="Delivered":
        return "Return cannot be initiated because the order had been successfully delivered."
    return f"Return request successfully initiated for order {order_id}."



tools = [get_order_status, calculate]
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0).bind_tools(tools)

SYSTEM = SystemMessage(content=(
    "You are a customer support agent. Use tools for order data or math. "
    "Never guess an order status. If a tool returns an error, say so honestly."
))


class State(TypedDict):
    messages: Annotated[list, add_messages]   # new messages are appended, not replaced


def agent_node(state: State) -> dict:
    reply = llm.invoke([SYSTEM] + state["messages"])
    return {"messages": [reply]}


graph = StateGraph(State)
graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode(tools))      # runs the tools the LLM asked for
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)   # tool call -> "tools", else END
graph.add_edge("tools", "agent")              # after tools, think again

app = graph.compile()

if __name__ == "__main__":
    question = "Check A101 and A102 and tell me which arrives first."
    for event in app.stream(
        {"messages": [("user", question)]},
        config={"recursion_limit": 10},        # same idea as MAX_STEPS
        stream_mode="values",
    ):
        event["messages"][-1].pretty_print()