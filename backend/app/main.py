"""FastAPI application entry point. Run with: uvicorn app.main:app --reload"""

from fastapi import FastAPI

from app import db
from app.config import get_settings

app = FastAPI(title=get_settings().app_name)


@app.get("/health")
def health() -> dict:
    """Liveness + database check used by the frontend and Docker.

    The API process answering at all means it is up; we also report whether
    Postgres is reachable so problems in the compose stack are easy to spot.
    """
    database_ok = db.check_database()
    return {
        "status": "ok",
        "database": "ok" if database_ok else "unavailable",
    }
