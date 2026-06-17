"""
Pytest fixtures.

Uses the same Postgres database configured via DATABASE_URL/SECRET_KEY
env vars (set in CI / locally), but wraps each test in a transaction
that's rolled back afterward, so tests don't pollute each other or
require a separate test database.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.db.base import Base, engine, SessionLocal
from app.db.deps import get_db
from app.main import app


@pytest.fixture(scope="session", autouse=True)
def _create_tables():
    """Ensure all tables exist for the test session (idempotent)."""
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture()
def db_session() -> Session:
    connection = engine.connect()
    transaction = connection.begin()
    session = SessionLocal(bind=connection)

    yield session

    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture()
def client(db_session: Session) -> TestClient:
    def _override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = _override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
