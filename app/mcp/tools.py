from app.tools.web_search import web_search
from app.tools.calculator import calculator


def search_tool(
    query: str
):

    return web_search(
        query,
        max_results=5
    )


def calculate_tool(
    expression: str
):

    return calculator(
        expression
    )


def generate_report_tool(
    title: str,
    content: str
):

    filename = "research_report.md"

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            f"# {title}\n\n"
        )

        file.write(content)

    return {
        "status": "created",
        "filename": filename,
    }


def send_message_tool(
    message: str
):

    return {
        "status": "simulated",
        "message": message,
    }