from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

# Load .env values
load_dotenv()

# DATABASE_URL from .env
# Example: postgresql://kpa_user:kpa_pass@localhost:5432/kpa_db
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise Exception("DATABASE_URL not found in .env file")

# Create engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True   # ensures stale connections closed automatically
)

# Create session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for SQLAlchemy models
Base = declarative_base()

