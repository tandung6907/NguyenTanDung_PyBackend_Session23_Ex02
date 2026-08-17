from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

PUBLIC_PATHS = {"/health"}


class AuthenticationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if request.method == "OPTIONS" or request.url.path in PUBLIC_PATHS:
            response = await call_next(request)
            response.headers["X-System-Name"] = "Learning Management System"
            return response

        if "authorization" not in request.headers:
            return JSONResponse(
                status_code=401,
                content={"detail": "Authorization header is required"},
            )

        response = await call_next(request)
        response.headers["X-System-Name"] = "Learning Management System"
        return response
