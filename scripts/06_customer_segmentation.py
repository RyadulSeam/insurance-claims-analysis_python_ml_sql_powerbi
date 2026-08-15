"""
06_customer_segmentation.py
------------------------------
Unsupervised K-Means segmentation of the customer base. Unlike the
classification/regression models in scripts 02-03, this does NOT need
a predictive relationship to demographics to be useful — it groups
customers by their actual claim behavior + profile, which is directly
actionable for underwriting review, pricing, and marketing regardless
of whether that behavior can be predicted in advance.

Cluster count (k=4) was chosen via silhouette score comparison across
k=3..6 (k=4 gave the most interpretable business segments without a
meaningful silhouette drop-off — see model_performance_summary.md).

Output: writes segment_profiles.csv (segment-level summary stats) and
customer_segments.csv (per-customer segment label) to the output/ dir,
ready to plug straight into the Power BI dashboard as a lookup table.
"""

import os
import warnings
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

import importlib.util
spec = importlib.util.spec_from_file_location(
    "preprocessing", os.path.join(os.path.dirname(__file__), "03_feature_preparation.py")
)
preprocessing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preprocessing)

warnings.filterwarnings("ignore")

SEGMENT_FEATURES = ["age", "vehicle_age", "household_income", "kids_driving", "claim_amount", "claim_freq"]

SEGMENT_LABELS = {
    0: "Low-Frequency, High-Severity",
    1: "Low-Risk / Low-Severity",
    2: "High-Frequency Repeat Claimants",
    3: "Family / Teen-Driver Exposure",
}


def choose_k(X_scaled, k_range=range(3, 7)) -> None:
    """Prints silhouette score per k so the choice of k=4 can be reproduced/audited."""
    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(X_scaled)
        sil = silhouette_score(X_scaled, labels, sample_size=5000, random_state=42)
        print(f"  k={k}: silhouette={sil:.4f}")


def run(df: pd.DataFrame, k: int = 4) -> pd.DataFrame:
    X = df[SEGMENT_FEATURES].copy()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    print("Silhouette scores by k:")
    choose_k(X_scaled)

    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    df = df.copy()
    df["segment"] = km.fit_predict(X_scaled)
    df["segment_label"] = df["segment"].map(SEGMENT_LABELS)

    profile = df.groupby(["segment", "segment_label"])[SEGMENT_FEATURES].mean().round(1)
    profile["customer_count"] = df.groupby("segment").size()
    profile["pct_of_base"] = (profile["customer_count"] / len(df) * 100).round(1)

    print("\nSegment profiles:")
    print(profile.to_string())

    return df, profile


if __name__ == "__main__":
    CLEANED_PATH = os.path.join("..", "data", "cleaned_data", "insurance_cleaned.csv")
    OUTPUT_DIR = os.path.join("..", "reports", "model_output")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = preprocessing.load_and_engineer(CLEANED_PATH)
    segmented_df, profile = run(df)

    profile.to_csv(os.path.join(OUTPUT_DIR, "segment_profiles.csv"))
    segmented_df[["id", "segment", "segment_label"]].to_csv(
        os.path.join(OUTPUT_DIR, "customer_segments.csv"), index=False
    )
    print(f"\nSaved segment_profiles.csv and customer_segments.csv to {OUTPUT_DIR}")
