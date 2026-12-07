from langchain_core.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph,START
from langgraph.prebuilt import ToolNode, tools_condition
import lg_agent
from lg_agent import State,agent_node, get_order_status,calculate
from langchain_google_genai import ChatGoogleGenerativeAI


@tool
def cancel_order(order_id:str)->str:
    "Cancel a customer order by it's order ID. This is irreversible"
    return {"status": f"Order{order_id} cancelled"}


tools=[get_order_status,calculate,cancel_order]
lg_agent.llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

graph=StateGraph(State)
graph.add_node("agent", agent_node)
graph.add_node("tools", TooNode(tools))
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")


app=graph.compile(checkpointer=MemorySaver(), interrupt_before=["tools"])

config={"configurable":{"thread_id":"t1"}}

app.invoke({"messages": [("user", "Please cancel order A101")]}, config)
state=app.get_state(config)
pending=state.values["messages"][-1].tool_calls
print("Agent want to run", pending)

if input("Approve?(y/n)").lower()=="y":
    result=app.invoke(None,config)
    print(result["messages"][-1].content)
else:
    print("Action denied. Nothing was executed. ")

    