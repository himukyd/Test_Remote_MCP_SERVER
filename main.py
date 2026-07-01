from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")


@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool
def random_number(min_value: int = 1, max_value: int = 100) -> int:
    """Generate a random number."""
    return random.randint(min_value, max_value)


@mcp.resource("info://server")
def server_info() -> str:
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add", "random_number"],
        "author": "Himanshu",
    }

    return json.dumps(info, indent=2)


if __name__ == "__main__":
    mcp.run(transport="streamable-http",host="0.0.0.0",port=8001,)
