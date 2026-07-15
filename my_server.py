from fastmcp import FastMCP

mcp =  FastMCP("Demo")

@mcp.tool
def greet(name: str) -> str:
    return f"Hello {name}"

