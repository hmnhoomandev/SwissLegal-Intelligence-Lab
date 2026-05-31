import pytest
import pandas as pd
from src.data_loader import load_raw_dataset


def test_load_raw_dataset_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_raw_dataset("data/raw/nonexistent.csv")


def test_load_raw_dataset_returns_dataframe(tmp_path):
    sample = tmp_path / "sample.csv"
    sample.write_text("id,text\n1,hello world\n")
    df = load_raw_dataset(str(sample))
    assert isinstance(df, pd.DataFrame)
    assert df.shape == (1, 2)
