from langgraph.checkpoint.memory import MemorySaver
from lg_agent import graph

app = graph.compile(checkpointer=MemorySaver())   # in-memory; use a database in production

config = {"configurable": {"thread_id": "customer-1"}}

app.invoke({"messages": [("user", "My name is Ravi. Check order A101.")]}, config)
result = app.invoke({"messages": [("user", "What is my name, and what did I just ask about?")]}, config)
print(result["messages"][-1].content)

# A different thread has separate memory
other = {"configurable": {"thread_id": "customer-2"}}
result = app.invoke({"messages": [("user", "What is my name?")]}, other)
print(result["messages"][-1].content)