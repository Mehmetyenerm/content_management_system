from fastapi import  File, UploadFile, APIRouter
from typing import Annotated

router = APIRouter(
    prefix="/files",
    tags=["File"]
)

@router.post("/")
async def create_file(file: Annotated[bytes | None, File()] = None):
    if not file:
        return {"message": "No file sent"}
    else:
        return {"file_size": len(file)}

@router.post("/upload/")
async def create_upload_file(file: UploadFile | None = None):
    if not file:
        return {"message": "No upload file sent"}
    else:
        return {"filename": file.filename}