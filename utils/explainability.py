import shap
import numpy as np


def get_shap_values(model, X):

    # ---------------- SAFETY: unwrap calibrated model ----------------
    base_model = model

    if hasattr(model, "base_estimator"):
        base_model = model.base_estimator

    elif hasattr(model, "calibrated_classifiers_"):
        base_model = model.calibrated_classifiers_[0].base_estimator

    # ---------------- SAFE SHAP ----------------
    try:
        explainer = shap.Explainer(base_model, X)
        shap_values = explainer(X)
        return shap_values.values, X

    except Exception:
        # fallback (prevents app crash)
        return np.zeros_like(X.values), X