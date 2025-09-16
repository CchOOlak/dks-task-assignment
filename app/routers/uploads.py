from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
from app.models.file_model import FileResponseModel
from app.core.errors.exceptions import NotFoundError, InternalServerError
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
            response_model=FileResponseModel
        )

    async def upload_file(self, file: UploadFile = File(...)):
        try: 
            if not file:
                raise NotFoundError("No file uploaded")

            saved_filename = self.file_service.save_file(file)
            file_url = f"{config.BASE_URL}/files/{saved_filename}"

            return {"filename": saved_filename, "url": file_url}
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise InternalServerError(str(e))


upload_router = UploadRouter().router
