from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:qwerty123@localhost:5432/churn_db"  # default fallback
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

print("✅ PostgreSQL Connected Successfully")


def get_db():
    """FastAPI dependency — DB session provide karta hai"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Sab tables create karo (agar exist na karein)"""
    Base.metadata.create_all(bind=engine)
