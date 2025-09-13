from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from app.core import config
from app.services.file_service import FileService


class FilesRouter:
    def __init__(self):
        self.router = APIRouter(prefix="/files", tags=["Files"])
        self.file_service = FileService()

        self.router.add_api_route(
            "/{filename}",
            self.get_file,
            methods=["GET"],
            response_class=FileResponse
        )

    async def get_file(self, filename: str):
        file_path = self.file_service.upload_dir / filename

        if not file_path.exists() or not file_path.is_file():
            raise HTTPException(status_code=404, detail="File not found")

        return FileResponse(path=file_path, filename=filename)
        

files_router = FilesRouter().router
