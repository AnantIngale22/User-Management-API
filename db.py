from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker, Session
from typing import Annotated
from fastapi import Depends
from databases import Database

from config import settings
from models import Base

# Database connections
database = Database(settings.DATABASE_URL)
metadata = MetaData()
engine = create_engine(settings.SYNC_DATABASE_URL)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)


def get_db() -> Session:
    """Database dependency for FastAPI."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Typed dependency for convenience
db_dependency = Annotated[Session, Depends(get_db)]