import pandas as pd


def preview_dataframe(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """Return the first rows of the DataFrame for display in the dashboard."""
    return df.head(n)


def get_dataset_summary(df: pd.DataFrame) -> dict:
    """Create a concise summary of a dataset for the dashboard."""
    summary = {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
    }
    return summary
