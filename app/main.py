"""
FastAPI application entrypoint.
"""

from fastapi import FastAPI

from app.core.config import settings
from app.routers import auth, tasks

app = FastAPI(title=settings.APP_NAME)

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/health")
def health():
    return {"status": "ok"}
