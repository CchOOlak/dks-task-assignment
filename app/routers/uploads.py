from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from app.services.file_service import FileService
from app.core import config


class UploadRouter:
    def __init__(self):
        self.router = APIRouter(prefix="/upload", tags=["Upload"])
        self.file_service = FileService()

        self.router.add_api_route(
            "/", 
            self.upload_file, 
            methods=["POST"], 
            response_class=JSONResponse
        )

    async def upload_file(self, file: UploadFile = File(...)):
        if not file:
            raise HTTPException(status_code=400, detail="No file uploaded")

        saved_filename = self.file_service.save_file(file)
        file_url = f"{config.BASE_URL}/files/{saved_filename}"

        return {"filename": saved_filename, "url": file_url}


upload_router = UploadRouter().router
