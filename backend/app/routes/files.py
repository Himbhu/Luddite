from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.file import FileRecord
from app.core.deps import get_current_user

router = APIRouter(prefix="/files", tags=["Files"])

@router.get("/")
def list_files(
    user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return (
        db.query(FileRecord)
        .filter(FileRecord.owner_id == user.id)
        .order_by(FileRecord.upload_time.desc())
        .all()
    )
