"""
01_etl_pipeline.py
--------------------
Loads the raw insurance policies dataset, cleans it, and applies the
feature engineering used throughout the rest of the project. Extracted
directly from the ETL section of the analysis notebook so it can run
standalone as part of a reproducible pipeline.

Run from the /scripts directory:
    python 01_etl_pipeline.py

Reads:  ../data/raw_data/insurance_policies_data.csv
Writes: ../data/cleaned_data/insurance_cleaned.csv
"""

import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.join("..", "data")
RAW_PATH = os.path.join(BASE_DIR, "raw_data", "insurance_policies_data.csv")
CLEANED_PATH = os.path.join(BASE_DIR, "cleaned_data", "insurance_cleaned.csv")


def load_raw(path: str = RAW_PATH) -> pd.DataFrame:
    """Load the raw CSV, falling back to tab-delimited if comma parsing collapses to 1 column."""
    try:
        df = pd.read_csv(path, delimiter=",")
        if df.shape[1] == 1:
            df = pd.read_csv(path, delimiter="\t")
        print(f" Raw dataset loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f" Raw dataset not found at {path}")


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[()]", "", regex=True)
    )
    print(" Column names standardized")
    return df


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    categorical_cols = [
        "car_color", "car_make", "car_model", "car_use",
        "coverage_zone", "education", "gender", "marital_status", "parent",
    ]
    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown")

    numeric_cols = ["claim_amount", "claim_freq", "household_income", "kids_driving"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0)

    print(" Missing values handled")
    return df


def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["birthdate"] = pd.to_datetime(df["birthdate"], errors="coerce")
    df["claim_amount"] = df["claim_amount"].astype(float)
    df["claim_freq"] = df["claim_freq"].astype(int)
    df["household_income"] = df["household_income"].astype(float)
    df["kids_driving"] = df["kids_driving"].astype(int)

    # Fix categorical inconsistencies
    df["marital_status"] = df["marital_status"].replace({"Seperated": "Separated"})

    print(" Data types converted")
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Age from BirthDate
    df["age"] = pd.to_datetime("today").year - df["birthdate"].dt.year

    # Age Groups
    age_bins = [0, 25, 40, 60, 100]
    age_labels = ["Youth", "Adult", "Middle-aged", "Senior"]
    df["age_group"] = pd.cut(df["age"], bins=age_bins, labels=age_labels, right=True)

    # Claim-to-Income Ratio
    df["claim_income_ratio"] = np.where(
        df["household_income"] > 0,
        df["claim_amount"] / df["household_income"],
        0,
    )

    # Risk Category based on Claim Frequency
    df["risk_category"] = pd.cut(
        df["claim_freq"],
        bins=[-1, 0, 1, 3, 10],
        labels=["No Claims", "Low", "Medium", "High"],
    )

    print(" Feature engineering completed")
    return df


def save_cleaned(df: pd.DataFrame, path: str = CLEANED_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)
    print(f" Cleaned dataset saved to: {path}")
    print(" Final shape:", df.shape)
    print(" Columns:", df.columns.tolist())


def run_pipeline(raw_path: str = RAW_PATH, cleaned_path: str = CLEANED_PATH) -> pd.DataFrame:
    df = load_raw(raw_path)
    df = standardize_columns(df)
    df = handle_missing_values(df)
    df = convert_types(df)
    df = engineer_features(df)
    save_cleaned(df, cleaned_path)
    return df


if __name__ == "__main__":
    run_pipeline()
