"""
07_risk_scoring_and_pareto.py
--------------------------------
Two descriptive (not predictive) scoring tools that are directly usable
by underwriting/pricing teams even though claims can't be predicted
in advance from this dataset:

1. Pareto concentration analysis — what share of customers drive 80%
   of total claim dollars (confirms/quantifies the ~55.5% figure from
   the EDA notebook on the full dataset).

2. A simple Risk-Adjusted Value Score per customer:
       score = household_income - (claim_amount * claim_freq)
   i.e. a customer's estimated premium-worthiness net of their
   historical claims burden. This is a transparent, auditable scoring
   rule (not a black-box model) intentionally chosen because the ML
   models in 02/03 have no real predictive power on this data — a
   rules-based score that underwriters can inspect and override is
   more honest and more useful in production than a coin-flip model.

Output: writes customer_risk_scores.csv to output/, joinable to the
segment labels from 04_customer_segmentation.py for the Power BI model.
"""

import os
import warnings
import pandas as pd

import importlib.util
spec = importlib.util.spec_from_file_location(
    "preprocessing", os.path.join(os.path.dirname(__file__), "03_feature_preparation.py")
)
preprocessing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preprocessing)

warnings.filterwarnings("ignore")


def pareto_analysis(df: pd.DataFrame) -> dict:
    customer_claims = df.groupby("id")["claim_amount"].sum().sort_values(ascending=False)
    cumulative_share = customer_claims.cumsum() / customer_claims.sum()
    pareto_cutoff_rank = (cumulative_share >= 0.8).idxmax()
    pareto_customer_count = cumulative_share.index.get_loc(pareto_cutoff_rank) + 1
    pareto_pct_of_base = round(pareto_customer_count / len(customer_claims) * 100, 1)

    print(f"{pareto_pct_of_base}% of customers account for 80% of total claim dollars")
    return {"pct_customers_for_80pct_claims": pareto_pct_of_base}


def risk_adjusted_score(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["lifetime_claims_burden"] = df["claim_amount"] * df["claim_freq"]
    df["risk_adjusted_value_score"] = df["household_income"] - df["lifetime_claims_burden"]

    df["value_tier"] = pd.qcut(
        df["risk_adjusted_value_score"], q=4,
        labels=["Tier 4 - Review", "Tier 3 - Standard", "Tier 2 - Preferred", "Tier 1 - Top Value"]
    )

    print("\nValue tier distribution:")
    print(df["value_tier"].value_counts().sort_index())

    return df[["id", "lifetime_claims_burden", "risk_adjusted_value_score", "value_tier"]]


if __name__ == "__main__":
    CLEANED_PATH = os.path.join("..", "data", "cleaned_data", "insurance_cleaned.csv")
    OUTPUT_DIR = os.path.join("..", "reports", "model_output")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = preprocessing.load_and_engineer(CLEANED_PATH)

    pareto_analysis(df)
    scores_df = risk_adjusted_score(df)

    scores_df.to_csv(os.path.join(OUTPUT_DIR, "customer_risk_scores.csv"), index=False)
    print(f"\nSaved customer_risk_scores.csv to {OUTPUT_DIR}")
