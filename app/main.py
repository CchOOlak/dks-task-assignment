from fastapi import FastAPI

app = FastAPI(title="FastAPI File Service")

@app.get("/")
async def read_root():
    return {"message": "Project initialized. Ready for next steps."}