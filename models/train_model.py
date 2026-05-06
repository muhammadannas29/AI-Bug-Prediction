import pandas as pd
import joblib
import numpy as np

from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.calibration import CalibratedClassifierCV

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/sample_dataset.csv")
df.columns = df.columns.str.strip().str.lower()

X = df.drop(columns=["defect"])
y = df["defect"]

# ---------------- TRAIN TEST SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ---------------- CLASS IMBALANCE FIX ----------------
pos_weight = (len(y) - sum(y)) / sum(y)

# ---------------- MODELS ----------------
base_models = {
    "random_forest": RandomForestClassifier(
        n_estimators=300,
        class_weight="balanced",
        random_state=42
    ),

    "logistic_regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ),

    "xgboost": XGBClassifier(
        eval_metric="logloss",
        scale_pos_weight=pos_weight,
        random_state=42
    )
}

metrics = {}

# ---------------- TRAIN + CALIBRATE ----------------
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

for name, base_model in base_models.items():

    model = CalibratedClassifierCV(
        base_model,
        method="isotonic",
        cv=cv
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    metrics[name] = {
        "accuracy": accuracy_score(y_test, preds),
        "precision": precision_score(y_test, preds),
        "recall": recall_score(y_test, preds),
        "f1": f1_score(y_test, preds)
    }

    joblib.dump(model, f"models/{name}.pkl")

joblib.dump(metrics, "models/model_metrics.pkl")

print("✅ Training complete with calibrated probabilities")