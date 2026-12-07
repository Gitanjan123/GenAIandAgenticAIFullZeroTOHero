from mcp.server.fastmcp import FastMCP

mcp=FastMCP("suppor-tools")

ORDERS={
    "A101":{"status":"Shipped", "eta":"26-Nov-2026"},
    "A102":{"status":"Processing","eta":"30-Nov-2026"}
}

@mcp.tool()
def get_order_status(order_id:str)->dict:
    """Look up the status and delivery date of a customer order by it's order ID, like A101."""
    return ORDERS.get(order_id.upper(),{"error":"Order not found"})

@mcp.resource("policy://refunds")
def refund_policy()->str:
    """The company refund policy."""
    return "Refunds are processed withing 5 to 7 buisness days after approval."

if __name__=="__main__":
    mcp.run()