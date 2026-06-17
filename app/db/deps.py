"""
FastAPI dependency that provides a DB session per-request and
guarantees it is closed afterward, even if the request raises.
"""

from typing import Generator

from sqlalchemy.orm import Session

from app.db.base import SessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
