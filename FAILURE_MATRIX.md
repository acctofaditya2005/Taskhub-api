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

(to be added)

## Build Failures

(to be added)
