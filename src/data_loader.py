import pandas as pd
from pathlib import Path
from sqlalchemy import Table, Column, Integer, String, MetaData, Text
from sqlalchemy.exc import SQLAlchemyError
from src.config import DATA_PATH, DATABASE_PATH
from src.database import get_database_engine


def load_raw_dataset(csv_path: str = DATA_PATH) -> pd.DataFrame:
    """Load the raw CSV dataset into a pandas DataFrame."""
    raw_path = Path(csv_path)
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw dataset not found at {csv_path}")
    df = pd.read_csv(raw_path)
    return df


def save_to_sqlite(df: pd.DataFrame, table_name: str = "legal_cases", database_path: str = DATABASE_PATH):
    """Save pandas DataFrame into a SQLite table for SQL-based ingestion."""
    engine = get_database_engine(database_path)
    try:
        df.to_sql(table_name, engine, if_exists="replace", index=False)
    except SQLAlchemyError as err:
        raise RuntimeError(f"Failed to save DataFrame to SQLite: {err}")


def load_from_sql(query: str, database_path: str = DATABASE_PATH) -> pd.DataFrame:
    """Load data from SQLite using a SQL query."""
    engine = get_database_engine(database_path)
    return pd.read_sql_query(query, engine)
