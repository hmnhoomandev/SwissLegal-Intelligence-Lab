from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib

MODEL_REGISTRY = {}


def train_classic_models(X, y, test_size: float = 0.2, random_state: int = 42):
    """Train a set of classical ML models for text classification."""
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)

    models = {
        "Naive Bayes": Pipeline([("tfidf", TfidfVectorizer(stop_words="english")), ("clf", MultinomialNB())]),
        "Logistic Regression": Pipeline([("tfidf", TfidfVectorizer(stop_words="english")), ("clf", LogisticRegression(max_iter=1000))]),
        "Linear SVM": Pipeline([("tfidf", TfidfVectorizer(stop_words="english")), ("clf", LinearSVC())]),
        "Random Forest": Pipeline([("tfidf", TfidfVectorizer(stop_words="english")), ("clf", RandomForestClassifier(n_estimators=100, random_state=random_state))]),
    }

    results = {}
    for name, pipeline in models.items():
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)
        results[name] = {
            "accuracy": accuracy_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred, average="weighted", zero_division=0),
            "recall": recall_score(y_test, y_pred, average="weighted", zero_division=0),
            "f1": f1_score(y_test, y_pred, average="weighted", zero_division=0),
            "classification_report": classification_report(y_test, y_pred, zero_division=0),
            "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
        }
        MODEL_REGISTRY[name] = pipeline
    return results


def save_model(model, path: str):
    """Persist a trained model to disk."""
    joblib.dump(model, path)
