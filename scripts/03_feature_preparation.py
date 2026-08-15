"""
03_feature_preparation.py
----------------------------
Loads the cleaned insurance dataset (output of 01_etl_pipeline.py) and
adds the additional features needed specifically for modeling —
vehicle_age and the has_claim binary target — on top of the
age/age_group/claim_income_ratio features already engineered in the
ETL step. Shared by every downstream ML script (04-07) in this project.

Usage:
    from importlib import import_module
    prep = import_module("03_feature_preparation")
    df = prep.load_and_engineer("../data/cleaned_data/insurance_cleaned.csv")
"""

import os
import pandas as pd
import numpy as np

NUMERIC_FEATURES = ["age", "vehicle_age", "household_income", "kids_driving"]
CATEGORICAL_FEATURES = [
    "car_use", "coverage_zone", "education",
    "gender", "marital_status", "parent",
]


def load_and_engineer(path: str) -> pd.DataFrame:
    """Load the cleaned CSV (from 01_etl_pipeline.py) and add model-specific features."""
    df = pd.read_csv(path)

    # birthdate/car_year survive the CSV round-trip as plain columns
    df["birthdate"] = pd.to_datetime(df["birthdate"], errors="coerce")

    current_year = pd.Timestamp.today().year
    df["vehicle_age"] = current_year - df["car_year"]

    # income_bin isn't saved by the ETL step (it's created ad hoc in the EDA notebook) — add it here
    if "income_bin" not in df.columns:
        df["income_bin"] = pd.qcut(
            df["household_income"], q=5, labels=["Q1", "Q2", "Q3", "Q4", "Q5"]
        )

    # Target used by the classification model: did this policyholder ever file a claim?
    df["has_claim"] = (df["claim_freq"] > 0).astype(int)

    return df


if __name__ == "__main__":
    CLEANED_PATH = os.path.join("..", "data", "cleaned_data", "insurance_cleaned.csv")
    df = load_and_engineer(CLEANED_PATH)
    print(f"Loaded and engineered {df.shape[0]:,} rows, {df.shape[1]} columns")
    print(df[NUMERIC_FEATURES + ["has_claim", "claim_amount"]].describe())
