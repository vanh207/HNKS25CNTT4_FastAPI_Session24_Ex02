import enum
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request ,status
from fastapi.responses import JSONResponse
from typing import Callable


class UserRole(str,enum.Enum):
    DISPATCHER ="DISPATCHER"
    DRIVER = "DRIVER"
    CUSTOMER_SUPPORT = "CUSTOMER_SUPPORT"


ROLE_PERMISSIONS = {
    ("POST","/api/v1/orders/assign") :{
        UserRole.DISPATCHER
    },

    ("PATCH","/api/v1/orders/status") :{
            UserRole.DISPATCHER,
            UserRole.DRIVER
    },

    ("GET","/api/v1/orders/track") :{
                UserRole.DISPATCHER,
                UserRole.DRIVER,
                UserRole.CUSTOMER_SUPPORT
        },
}

class FlashMoveRBACMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request:Request, call_next:Callable):
        method = request.method
        path = request.url.path

        required_roles = ROLE_PERMISSIONS.get((method,path))
        if not required_roles:
            return await call_next(request)

        role_header = request.headers.get("X-Role-Identity")

        error_response = JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={"status": "Rejected", "reason": "Unauthorized action for this role"}
        )

        if not role_header:
            return error_response

        try:
            user_role = UserRole(role_header.upper())
        except ValueError:
            return error_response

        if user_role not in required_roles:
            return error_response

        return await call_next(request)