"""Engine and session factory.

Defaults to the local docker compose database. The URL comes from
TESTWARDEN_DATABASE_URL in every deployed environment (Section 5.8: keys live
in the API container's environment only).
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)


def get_db():
    """FastAPI dependency yielding a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
