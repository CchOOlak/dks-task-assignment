from fastapi import FastAPI

app = FastAPI(title="dks-task-assignment API")
from app.routers import upload_router, files_router
app.include_router(upload_router)
app.include_router(files_router)

@app.get("/")
async def read_root():
    return {"message": "Project initialized. Ready for next steps."}
