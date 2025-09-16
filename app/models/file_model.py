from pydantic import BaseModel, StrictStr

class FileResponseModel(BaseModel):
    filename: StrictStr
    url: StrictStr
