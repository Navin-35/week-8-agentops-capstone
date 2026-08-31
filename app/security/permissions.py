from enum import Enum


class Permission(str, Enum):

    READ = "read"

    WRITE = "write"

    SENSITIVE = "sensitive"


TOOL_PERMISSIONS = {

    "web_search": Permission.READ,

    "calculator": Permission.READ,

    "generate_report": Permission.WRITE,

    "send_message": Permission.SENSITIVE,

    "delete_data": Permission.SENSITIVE,
}


def get_tool_permission(
    tool_name: str
) -> Permission:

    return TOOL_PERMISSIONS.get(
        tool_name,
        Permission.SENSITIVE
    )