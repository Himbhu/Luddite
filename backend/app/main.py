from fastapi import FastAPI
from app.db import Base, engine
from app.routes import auth, upload, files

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Luddite Medical Platform")

app.include_router(auth)
app.include_router(upload)
app.include_router(files)
