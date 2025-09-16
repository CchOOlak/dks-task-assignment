from fastapi import FastAPI
from app.routers import upload_router, files_router
from app.core.errors.errorHandler import GlobalExceptionHandler
from app.core.errors.exceptions import AppException

app = FastAPI(title="dks-task-assignment API")
app.include_router(upload_router)
app.include_router(files_router)

exception_handler = GlobalExceptionHandler()
app.add_exception_handler(AppException, GlobalExceptionHandler.app_exception_handler)

@app.get("/")
async def read_root():
    return {"message": "Project initialized. Ready for next steps."}
