"""
Application configuration.

Settings are loaded from environment variables (and a local .env file
during development). This module is intentionally strict: required
settings have NO default values, so a missing environment variable
fails fast at startup with a clear Pydantic validation error rather
than silently falling back to something insecure.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # --- App ---
    APP_NAME: str = "agentic-dev-platform"
    ENVIRONMENT: str = "development"

    # --- Database ---
    DATABASE_URL: str  # e.g. postgresql+psycopg2://user:pass@host:5432/dbname

    # --- Auth / JWT ---
    SECRET_KEY: str  # required, no default on purpose — see config-failure scenarios
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30


settings = Settings()
