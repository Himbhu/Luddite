from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.file import FileRecord
from app.storage import save_file
from app.core.deps import get_current_user  # FIXED

router = APIRouter(prefix="/upload", tags=["upload"])

ALLOWED_TYPES = {
    "image/png",
    "image/jpeg",
    "application/pdf"
}

@router.post("/")
def upload_file(
    file: UploadFile = File(...),
    user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Unsupported file type")

    path = save_file(file)

    record = FileRecord(
        original_name=file.filename,
        file_type=file.content_type.split("/")[0],
        mime_type=file.content_type,
        storage_path=path,
        size_bytes=file.size or 0,
        owner_id=user.id
    )

    db.add(record)
    db.commit()

    return {"status": "uploaded"}
