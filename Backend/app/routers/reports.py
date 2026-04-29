from fastapi import APIRouter,UploadFile,File,HTTPException
from fastapi.responses import FileResponse
import os
import shutil
 
router=APIRouter(
prefix="/patients",
tags=["Patient Files"]
)
 
UPLOAD_ROOT="app/uploads"
 
os.makedirs(
UPLOAD_ROOT,
exist_ok=True
)
 
 
@router.post("/{patient_id}/upload")
def upload_file(
patient_id:int,
file:UploadFile=File(...)
):
    folder=f"{UPLOAD_ROOT}/{patient_id}"
 
    os.makedirs(
        folder,
        exist_ok=True
    )
 
    path=f"{folder}/{file.filename}"
 
    with open(path,"wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )
 
    return {
      "uploaded":file.filename
    }
 
 
@router.get("/{patient_id}/files")
def list_files(
patient_id:int
):
    folder=f"{UPLOAD_ROOT}/{patient_id}"
 
    if not os.path.exists(folder):
        return []
 
    return os.listdir(folder)
 
 
@router.get("/{patient_id}/files/{file_name}/download")
def download_file(
patient_id:int,
file_name:str
):
    path=f"{UPLOAD_ROOT}/{patient_id}/{file_name}"
 
    if not os.path.exists(path):
        raise HTTPException(
            404,
            "file not found"
        )
 
    return FileResponse(
        path=path,
        filename=file_name
    )
 