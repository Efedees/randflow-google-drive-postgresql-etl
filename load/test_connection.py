import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from config.config import engine

try:
    with engine.connect() as connection:
        print("Successfully connected to PostgreSQL!")
except Exception as error:
    print("Database connection failed:", error)