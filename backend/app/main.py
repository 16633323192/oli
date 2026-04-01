from fastapi import FastAPI

from app.api.projects import router as project_router
from app.core.config import settings
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)
app.include_router(project_router)


@app.get("/health")
def health():
    return {"status": "ok"}
