import sqlite3
from pathlib import Path
from sqlalchemy import create_engine
from src.config import DATABASE_PATH


def get_database_engine(database_path: str = DATABASE_PATH):
    """Create a SQLAlchemy engine for the local SQLite database."""
    db_url = f"sqlite:///{database_path}"
    return create_engine(db_url, connect_args={"check_same_thread": False})


def create_database(database_path: str = DATABASE_PATH):
    """Ensure the SQLite database folder exists and a database file is ready."""
    db_file = Path(database_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)
    engine = get_database_engine(database_path)
    return engine


def execute_query(sql: str, engine=None):
    """Run a SQL query against the SQLite database and return a pandas DataFrame."""
    import pandas as pd

    if engine is None:
        engine = get_database_engine()
    return pd.read_sql_query(sql, engine)
