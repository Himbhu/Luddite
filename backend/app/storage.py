import os
import uuid
from fastapi import UploadFile
from app.config import settings

os.makedirs(settings.DATA_DIR, exist_ok=True)


def save_file(file: UploadFile) -> str:
    file_id = str(uuid.uuid4())
    ext = file.filename.split(".")[-1]
    path = os.path.join(settings.DATA_DIR, f"{file_id}.{ext}")

    with open(path, "wb") as f:
        f.write(file.file.read())

    return path
