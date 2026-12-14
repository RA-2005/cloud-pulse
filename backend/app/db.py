"""Database engine. Phase 1 adds sessions and models on top of this."""

from sqlalchemy import create_engine, text

from app.config import get_settings

# pool_pre_ping tests a pooled connection before using it, so a restarted
# database does not hand us a dead connection.
engine = create_engine(get_settings().database_url, pool_pre_ping=True)


def check_database() -> bool:
    """Return True if we can run a trivial query against Postgres."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        # Any failure (DB down, wrong password, DNS) means "not reachable" for health purposes.
        return False
