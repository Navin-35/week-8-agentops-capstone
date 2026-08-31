from app.security.permissions import (
    Permission,
    get_tool_permission,
)


class AuthorizationManager:

    def check(
        self,
        tool_name: str
    ) -> dict:

        permission = get_tool_permission(
            tool_name
        )


        if permission == Permission.READ:

            return {
                "allowed": True,
                "requires_approval": False,
                "permission": permission.value,
            }


        if permission == Permission.WRITE:

            return {
                "allowed": True,
                "requires_approval": False,
                "permission": permission.value,
            }


        return {
            "allowed": False,
            "requires_approval": True,
            "permission": permission.value,
        }


authorization_manager = AuthorizationManager()