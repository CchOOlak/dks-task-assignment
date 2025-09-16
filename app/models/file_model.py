# app/models/file_model.py
from pydantic import BaseModel

class FileResponseModel(BaseModel):
    filename: str
    url: str
