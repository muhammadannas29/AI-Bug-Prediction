import joblib
import numpy as np
import pandas as pd
from utils.preprocessing import preprocess, FEATURE_COLUMNS


def load_model(name):
    return joblib.load(f"models/{name}.pkl")


def predict(model_name, input_dict):

    model = load_model(model_name)

    df = pd.DataFrame([input_dict])
    df = preprocess(df)

    X = df[FEATURE_COLUMNS]

    prob = model.predict_proba(X)[0][1]

    # ---------------- FIX EXTREME PROBABILITY ----------------
    prob = np.clip(prob, 0.05, 0.95)

    risk = float(prob * 100)
    pred = model.predict(X)[0]

    # ---------------- SEVERITY ----------------
    if risk < 30:
        severity = "Low"
    elif risk < 70:
        severity = "Medium"
    else:
        severity = "High"

    return pred, risk, severity