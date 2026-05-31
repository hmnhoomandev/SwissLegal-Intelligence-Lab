import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from a .env file if it exists.
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
DATABASE_DIR = DATA_DIR / "database"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
DATA_PATH = os.getenv("DATA_PATH", str(RAW_DATA_DIR / "swiss_federal_supreme_court_dataset.csv"))
DATABASE_PATH = os.getenv("DATABASE_PATH", str(DATABASE_DIR / "legal_cases.db"))

# In a real production-ready project, secrets are never committed.
# This file keeps project settings consistent and allows later expansion.
