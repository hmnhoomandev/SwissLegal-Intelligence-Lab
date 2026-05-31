import re
import pandas as pd
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


def clean_text(raw_text: str) -> str:
    """Apply standard text cleaning steps to a raw legal text document."""
    if not isinstance(raw_text, str):
        return ""

    text = raw_text.lower()
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s\.\,\؛\:\-\_\u0600-\u06FF]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def prepare_raw_and_cleaned(df: pd.DataFrame, text_column: str = "text") -> pd.DataFrame:
    """Keep both raw and cleaned versions of the legal text in the DataFrame."""
    df = df.copy()
    df["raw_text"] = df[text_column].astype(str)
    df["cleaned_text"] = df["raw_text"].apply(clean_text)
    return df


def add_text_features(df: pd.DataFrame, text_column: str = "cleaned_text") -> pd.DataFrame:
    """Create simple metadata features from the cleaned text."""
    df = df.copy()
    df["word_count"] = df[text_column].astype(str).apply(lambda x: len(x.split()))
    df["sentence_count"] = df[text_column].astype(str).apply(lambda x: x.count('.') + x.count('!') + x.count('?') + 1)
    df["character_count"] = df[text_column].astype(str).apply(len)
    return df
