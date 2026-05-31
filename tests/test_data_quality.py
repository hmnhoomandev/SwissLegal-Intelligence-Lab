import pandas as pd
from src.data_quality import summarize_data_quality


def test_summarize_data_quality_counts_rows_columns():
    df = pd.DataFrame({"a": [1, 1], "b": ["x", "x"]})
    result = summarize_data_quality(df)
    assert result["num_rows"] == 2
    assert result["num_columns"] == 2
    assert result["duplicate_rows"] == 1
