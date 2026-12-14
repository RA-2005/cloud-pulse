"""Application settings, read from environment variables (and a local .env file).

pydantic-settings maps each field to an env var of the same name (case-insensitive),
so DATABASE_URL in the environment fills `database_url` below.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "CloudPulse API"
    # Default points at a local Postgres; docker-compose overrides it with the `db` host.
    database_url: str = "postgresql+psycopg://cloudpulse:cloudpulse@localhost:5432/cloudpulse"


@lru_cache  # build Settings once and reuse it, instead of re-reading env on every call
def get_settings() -> Settings:
    return Settings()
