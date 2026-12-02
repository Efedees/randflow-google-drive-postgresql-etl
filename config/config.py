
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

# Find the project's main folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load database settings from .env
load_dotenv(PROJECT_ROOT / ".env")

# Build the database connection
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

# Create the SQLAlchemy engine
engine = create_engine(DATABASE_URL)
