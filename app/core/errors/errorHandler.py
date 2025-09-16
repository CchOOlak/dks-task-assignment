from fastapi import Request
from fastapi.responses import JSONResponse
from .exceptions import AppException

class GlobalExceptionHandler:
    @staticmethod
    async def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": exc.detail,
                "status_code": exc.status_code,
                "path": str(request.url)
            }
        )
