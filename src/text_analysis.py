import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.corpus import stopwords
from collections import Counter


def compute_tfidf_top_terms(texts: list[str], max_features: int = 50) -> pd.DataFrame:
    """Return the top TF-IDF terms across a list of documents."""
    vectorizer = TfidfVectorizer(max_features=max_features, stop_words="english")
    matrix = vectorizer.fit_transform(texts)
    feature_names = vectorizer.get_feature_names_out()
    sums = matrix.sum(axis=0).A1
    ranked = sorted(zip(feature_names, sums), key=lambda x: x[1], reverse=True)
    return pd.DataFrame(ranked, columns=["term", "tfidf_score"])


def get_top_word_frequency(texts: list[str], n: int = 30) -> pd.DataFrame:
    """Count the most frequent words in a corpus."""
    corpus = " ".join(texts).lower().split()
    tokens = [token for token in corpus if token.isalpha()]
    counts = Counter(tokens)
    return pd.DataFrame(counts.most_common(n), columns=["word", "count"])
