# Failure Matrix — Ground Truth

This file is the answer key for evaluating the AI CI/CD Failure
Investigator. Each row is a deliberately broken commit, isolated on
its own branch off `main`. For each one, the failure category, root
cause, broken file, and expected fix are known with certainty because
they were engineered, not discovered.

When scoring the investigator, compare its output against this table:
did it pick the correct category, did it point at the correct file,
did its root-cause explanation match the actual cause, and was its
suggested fix correct.

## Dependency Failures

| Branch | Cause | Broken file | Expected fix |
|---|---|---|---|
| `break/dep-missing-jose` | `python-jose[cryptography]` removed from requirements.txt; app imports `jose` in `security.py` | `requirements.txt` | Re-add `python-jose[cryptography]==3.3.0` |
| `break/dep-typo-package` | Package name typo: `pydantic-settings` misspelled as `pydantic-setting` | `requirements.txt` | Fix typo to `pydantic-settings` |
| `break/dep-version-conflict` | `email-validator` pinned to a nonexistent version, pip install fails to resolve | `requirements.txt` | Pin to a real, existing version |

## Test Failures

(to be added)

## Configuration Failures

(to be added)

## Database Failures

(to be added)

## Infrastructure Failures

⚠️ **Verification caveat:** none of these three could be tested with an actual
`docker build` / `docker compose up` in the sandbox used to build this repo
(no Docker daemon was available there). Each is based on documented,
well-known Docker/Compose behavior, not an observed failure. **Before relying
on these for eval scoring, run each branch through real GitHub Actions once
and update this table with the actual error text and CI step it fails at.**

| Branch | Cause | Broken file | Expected failure (reasoned, not yet observed) | Expected fix |
|---|---|---|---|---|
| `break/infra-bad-base-image` | `Dockerfile` `FROM python:3.12.99-slim`, a tag that doesn't exist | `Dockerfile` | `docker build` fails pulling the base image at the first layer | Revert to `python:3.12-slim` |
| `break/infra-missing-healthcheck` | Postgres healthcheck removed; `app`'s `depends_on` uses list form instead of `condition: service_healthy` | `docker-compose.yml` | App container may start before Postgres accepts connections; connection-refused on startup, possibly intermittent | Restore healthcheck + `condition: service_healthy` |
| `break/infra-dockerignore-excludes-app` | `.dockerignore` has a bare `app` entry, excluding the `app/` source directory from the build context | `.dockerignore` | `COPY ./app /code/app` copies nothing meaningful; container has no app code, fails on container start | Remove `app` line from `.dockerignore` |

Note: as of `break/infra-bad-base-image` onward, these branches are based on
the strengthened `main` (commit `512ff6d`), where the CI `build` job actually
runs `docker compose up` and checks `/health`, not just `docker build`. The
12 earlier branches (Dependency/Test/Configuration/Database) predate that
change and only exercise the simpler `docker build` step in their `build`
job.

## Build Failures

All three fail at the CI **lint** step first (ruff catches each one with a
different rule), before pytest ever runs. If lint were skipped, each also
fails at Python import/class-definition time with a distinct error.

| Branch | Cause | Broken file | Ruff rule | Runtime error (if lint skipped) | Expected fix |
|---|---|---|---|---|---|
| `break/build-bad-import` | Imports nonexistent `NotARealFunction` from `sqlalchemy` | `app/models/task.py` | F401 unused import | `ImportError: cannot import name 'NotARealFunction' from 'sqlalchemy'` | Remove the bad name from the import |
| `break/build-circular-import` | `models/task.py` imports `router` from `routers/tasks.py`, which already imports from `models/task.py` | `app/models/task.py` | F401 unused import | `ImportError: cannot import name 'router' ... (most likely due to a circular import)` | Remove the import; models must not import from routers |
| `break/build-bad-type-annotation` | `TaskOut.owner` annotated as `OwnerInfo`, a type that was never defined/imported | `app/schemas/task.py` | F821 undefined name | `NameError: name 'OwnerInfo' is not defined` | Remove the line, or properly define/import `OwnerInfo` |

Note: all three Build Failure branches sit on top of the strengthened `main`
(commit `512ff6d`).
