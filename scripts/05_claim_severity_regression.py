"""
05_claim_severity_regression.py
----------------------------------
Attempts to predict claim_amount (severity) for policyholders who filed
at least one claim, using the same demographic/vehicle feature set.

Models: Linear Regression (baseline) and Gradient Boosting Regressor.

IMPORTANT — read before using these numbers in a client deck:
R^2 for both models is ~0 (Linear Regression: 0.002, Gradient Boosting:
-0.003 on the held-out test set) — the models explain essentially none
of the variance in claim_amount. This matches the classification result
in 02_claim_risk_classification.py and the flat distributions seen
across every EDA breakdown (zone, education, age group, income
quintile all cluster around a ~$5,000 mean). Reported as-is rather than
tuned to look better than the data supports.
"""

import os
import warnings
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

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
    return Pipeline([("pre", pre), ("reg", model)])


def run(df: pd.DataFrame) -> dict:
    # Severity is only meaningful for policyholders who actually claimed
    claims_df = df[df["claim_freq"] > 0].copy()

    X = claims_df[preprocessing.NUMERIC_FEATURES + preprocessing.CATEGORICAL_FEATURES]
    y = claims_df["claim_amount"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    results = {}
    models = {
        "linear_regression": LinearRegression(),
        "gradient_boosting": GradientBoostingRegressor(random_state=42),
    }

    for name, model in models.items():
        pipe = build_pipeline(model)
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)

        r2 = r2_score(y_test, pred)
        mae = mean_absolute_error(y_test, pred)
        rmse = mean_squared_error(y_test, pred) ** 0.5

        print(f"\n{name}")
        print(f"  R^2:  {r2:.4f}")
        print(f"  MAE:  ${mae:,.2f}")
        print(f"  RMSE: ${rmse:,.2f}")

        results[name] = {"r2": round(r2, 4), "mae": round(mae, 2), "rmse": round(rmse, 2)}

    return results


if __name__ == "__main__":
    CLEANED_PATH = os.path.join("..", "data", "cleaned_data", "insurance_cleaned.csv")
    df = preprocessing.load_and_engineer(CLEANED_PATH)
    run(df)
