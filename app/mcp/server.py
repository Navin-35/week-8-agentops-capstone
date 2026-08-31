from mcp.server.fastmcp import FastMCP

from app.mcp.tools import (
    search_tool,
    calculate_tool,
    generate_report_tool,
    send_message_tool,
)

from app.mcp.resources import (
    get_system_resource,
)


mcp = FastMCP(
    "AgentOps"
)


@mcp.tool()
def search(
    query: str
):

    return search_tool(query)


@mcp.tool()
def calculate(
    expression: str
):

    return calculate_tool(expression)


@mcp.tool()
def generate_report(
    title: str,
    content: str
):

    return generate_report_tool(
        title,
        content
    )


@mcp.tool()
def send_message(
    message: str
):

    return send_message_tool(
        message
    )


@mcp.resource(
    "agentops://capabilities"
)
def capabilities():

    return get_system_resource()


if __name__ == "__main__":

    mcp.run()