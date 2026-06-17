# agentic-dev-platform

A small FastAPI backend (JWT auth + Tasks CRUD, Postgres, Docker, GitHub
Actions CI) used as the **target/eval application** for a separate
AI CI/CD Failure Investigator project.

This repo is intentionally simple. Its job is not to be impressive on
its own — it exists so that CI failures can be introduced on purpose,
with a known ground-truth answer (failure category, root-cause file,
correct fix) for each one. That known-answer dataset is what makes it
possible to score an AI failure-investigation system with real
accuracy numbers instead of guesswork.

## Stack

- FastAPI
- PostgreSQL (via SQLAlchemy + Alembic)
- JWT auth (python-jose, passlib/bcrypt)
- Docker / docker-compose
- pytest
- GitHub Actions (lint, test, build)

## Features

- `POST /auth/register` — create a user
- `POST /auth/login` — obtain a JWT access token
- `POST /tasks`, `GET /tasks`, `GET /tasks/{id}`, `PATCH /tasks/{id}`,
  `DELETE /tasks/{id}` — Task CRUD, scoped to the authenticated user

## Local setup

```bash
cp .env.example .env
docker compose up --build
```

The API will be available at `http://localhost:8000`. Interactive docs
at `http://localhost:8000/docs`.

## Running tests locally (without Docker)

```bash
pip install -r requirements.txt
# Start a local Postgres and create the agentic_dev_platform database,
# or point DATABASE_URL at one you already have running.
export DATABASE_URL="postgresql+psycopg2://postgres:postgres@localhost:5432/agentic_dev_platform"
export SECRET_KEY="dev-secret-key-for-testing"

alembic upgrade head
pytest -v
```

## Intentionally broken commits

This repo's branches/tags include a set of intentionally broken
commits, each mapped to a specific CI/CD failure category (Dependency,
Test, Configuration, Database, Infrastructure, Build). Each broken
commit has a documented ground-truth root cause, the file responsible,
and the expected fix — see `FAILURE_MATRIX.md` (added alongside the
broken commits) for the full list.

These are used to evaluate the AI CI/CD Failure Investigator's
classification accuracy, root-cause accuracy, and file-retrieval
accuracy against known answers.
