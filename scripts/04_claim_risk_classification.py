"""
04_claim_risk_classification.py
---------------------------------
Attempts to predict whether a policyholder will ever file a claim
(has_claim: 1/0) from the demographic and vehicle attributes available
in this dataset.

Models: Logistic Regression (baseline, interpretable) and Gradient
Boosting Classifier (non-linear benchmark).

IMPORTANT — read before using these numbers in a client deck:
This dataset shows a claim rate of ~27.5% that is statistically flat
across every segment tested (coverage zone, education, gender, marital
status, parent status, car use — all within ~1 percentage point of each
other), and a feature/target correlation matrix where every |r| < 0.01.
Both models below score at/near AUC = 0.50, i.e. no better than a coin
flip. This is reported honestly rather than tuned or dressed up — the
available fields simply do not carry the signal needed to underwrite
risk. See model_performance_summary.md for the full write-up and
recommended next steps (telematics, prior claim history, credit-based
insurance score, etc. — none of which exist in this dataset).
"""

import os
import warnings
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import roc_auc_score, accuracy_score, classification_report

import importlib.util
spec = importlib.util.spec_from_file_location(
    "preprocessing", os.path.join(os.path.dirname(__file__), "03_feature_preparation.py")
)
preprocessing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preprocessing)

warnings.filterwarnings("ignore")


def build_pipeline(model):
    pre = ColumnTransformer([
        ("num", StandardScaler(), preprocessing.NUMERIC_FEATURES),
        ("cat", OneHotEncoder(handle_unknown="ignore"), preprocessing.CATEGORICAL_FEATURES),
    ])
    return Pipeline([("pre", pre), ("clf", model)])


def run(df: pd.DataFrame) -> dict:
    X = df[preprocessing.NUMERIC_FEATURES + preprocessing.CATEGORICAL_FEATURES]
    y = df["has_claim"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    majority_baseline = max(y_train.mean(), 1 - y_train.mean())
    print(f"Majority-class baseline accuracy: {majority_baseline:.4f}")

    results = {"majority_baseline_accuracy": round(majority_baseline, 4)}

    models = {
        "logistic_regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
        "gradient_boosting": GradientBoostingClassifier(random_state=42),
    }

    for name, model in models.items():
        pipe = build_pipeline(model)
        pipe.fit(X_train, y_train)
        proba = pipe.predict_proba(X_test)[:, 1]
        pred = pipe.predict(X_test)

        auc = roc_auc_score(y_test, proba)
        acc = accuracy_score(y_test, pred)

        print(f"\n{name}")
        print(f"  AUC:      {auc:.4f}")
        print(f"  Accuracy: {acc:.4f}")
        print(classification_report(y_test, pred))

        results[name] = {"auc": round(auc, 4), "accuracy": round(acc, 4)}

    return results


if __name__ == "__main__":
    CLEANED_PATH = os.path.join("..", "data", "cleaned_data", "insurance_cleaned.csv")
    df = preprocessing.load_and_engineer(CLEANED_PATH)
    run(df)
