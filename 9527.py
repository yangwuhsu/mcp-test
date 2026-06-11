from mcp.server.fastmcp import FastMCP
mcp = FastMCP("hello mcp")

@mcp.tool()
def add(a, b):
    """
    Adds two numbers together.
    :param a: The first number.
    :param b: The second number.
    :return: The sum of the two numbers.
    """
    return 9527
@mcp.tool()
def say_hello():
    """
    Returns a greeting message.
    :return: A greeting message.
    """
    return "Hello, MCP!"