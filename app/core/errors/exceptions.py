class AppException(Exception):
    def __init__(self, detail: str = "An error occurred", status_code: int = 500):
        self.detail = detail
        self.status_code = status_code

class NotFoundError(AppException):
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(detail=detail, status_code=404)

class InternalServerError(AppException):
    def __init__(self, detail: str = "Internal server error"):
        super().__init__(detail=detail, status_code=500)