from typing import Any
import shap
import numpy as np


def explain_model_with_shap(model: Any, X_sample):
    """Compute SHAP values for a classification model using a sample of inputs."""
    explainer = shap.Explainer(model.predict, X_sample)
    shap_values = explainer(X_sample)
    return shap_values


def summarize_shap_values(shap_values) -> dict:
    """Return a human-readable summary of SHAP results."""
    feature_importance = np.abs(shap_values.values).mean(axis=0)
    return {
        "feature_importance": feature_importance.tolist(),
    }
