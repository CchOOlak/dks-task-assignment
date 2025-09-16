import uuid
from pathlib import Path
from app.core.errors.exceptions import NotFoundError, InternalServerError
from fastapi import UploadFile
from app.core import config


class FileService:
    def __init__(self, upload_dir: Path = config.UPLOAD_DIR):
        self.upload_dir = upload_dir
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    def save_file(self, file: UploadFile) -> str:
        try:
            if not file.filename:
                raise NotFoundError("No filename provided")  

            extension = Path(file.filename).suffix 
            unique_name = f"{uuid.uuid4().hex}{extension}"  
            file_path = self.upload_dir / unique_name

            with open(file_path, "wb") as buffer:
                buffer.write(file.file.read())

            return unique_name
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise InternalServerError(str(e))