import pandas as pd


def summarize_data_quality(df: pd.DataFrame) -> dict:
    """Return a summary of common quality issues in the dataset."""
    quality = {
        "num_rows": len(df),
        "num_columns": len(df.columns),
        "missing_values": df.isna().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_types": df.dtypes.astype(str).to_dict(),
    }
    return quality


def report_text_quality(df: pd.DataFrame, text_column: str = "text") -> dict:
    """Analyze common text quality issues for a text field."""
    if text_column not in df.columns:
        raise ValueError(f"Text column '{text_column}' not found in DataFrame.")

    text_series = df[text_column].astype(str)
    lengths = text_series.str.len()
    quality = {
        "empty_texts": int((text_series.str.strip() == "").sum()),
        "min_length": int(lengths.min()),
        "max_length": int(lengths.max()),
        "average_length": float(lengths.mean()),
        "std_length": float(lengths.std()),
    }
    return quality


def find_inconsistent_categorical_values(df: pd.DataFrame, categorical_columns: list[str]) -> dict:
    """Identify inconsistent values in categorical features."""
    issues = {}
    for col in categorical_columns:
        if col in df.columns:
            unique_values = df[col].dropna().unique().tolist()
            issues[col] = unique_values
    return issues
