import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sentence_transformers import SentenceTransformer


def build_bow_features(text_series: pd.Series, max_features: int = 2000):
    """Build Bag-of-Words features from a text series."""
    vectorizer = CountVectorizer(max_features=max_features, stop_words="english")
    feature_matrix = vectorizer.fit_transform(text_series)
    return feature_matrix, vectorizer


def build_tfidf_features(text_series: pd.Series, max_features: int = 2000):
    """Build TF-IDF features from a text series."""
    vectorizer = TfidfVectorizer(max_features=max_features, stop_words="english")
    feature_matrix = vectorizer.fit_transform(text_series)
    return feature_matrix, vectorizer


def build_sentence_embeddings(text_series: pd.Series, model_name: str = "all-MiniLM-L6-v2"):
    """Build transformer sentence embeddings for the text series."""
    model = SentenceTransformer(model_name)
    embeddings = model.encode(text_series.tolist(), show_progress_bar=False)
    return embeddings, model
