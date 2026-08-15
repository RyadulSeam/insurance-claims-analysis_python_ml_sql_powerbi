"""
02_eda_visualizations.py
---------------------------
Generates every exploratory chart from the analysis notebook and saves
them to notebooks/eda_images/, using the exact same titles as filenames
so they match what's referenced in the README/notebook.

Run from the /scripts directory (after 01_etl_pipeline.py):
    python 02_eda_visualizations.py

Reads:  ../data/cleaned_data/insurance_cleaned.csv
Writes: ../notebooks/eda_images/*.png (13 charts)
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid", context="talk")

CLEANED_PATH = os.path.join("..", "data", "cleaned_data", "insurance_cleaned.csv")
EDA_IMAGE_DIR = os.path.join("..", "notebooks", "eda_images")


def save_fig(title: str) -> None:
    """Save the current matplotlib figure using the chart title as the exact filename."""
    os.makedirs(EDA_IMAGE_DIR, exist_ok=True)
    path = os.path.join(EDA_IMAGE_DIR, f"{title}.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f" Saved: {path}")


def claim_amount_distribution(df: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 6))
    sns.histplot(df["claim_amount"], bins=50, kde=True, color="#1f77b4")
    title = "Distribution of Claim Amounts"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Claim Amount (USD)")
    plt.ylabel("Frequency")
    plt.grid(True, linestyle="--", alpha=0.7)
    save_fig(title)


def claims_by_coverage_zone_total(df: pd.DataFrame) -> None:
    zone_claims = df.groupby("coverage_zone")["claim_amount"].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=zone_claims.index, y=zone_claims.values, hue=zone_claims.index, palette="Blues", legend=False)
    title = "Total Claims by Coverage Zone"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Coverage Zone", fontsize=12, fontweight="bold")
    plt.ylabel("Total Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_fig(title)


def claims_by_education(df: pd.DataFrame) -> None:
    edu_claims = df.groupby("education")["claim_amount"].mean().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=edu_claims.index, y=edu_claims.values, hue=edu_claims.index, palette="Greens", legend=False)
    title = "Average Claim Amount by Education Level"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Education", fontsize=12, fontweight="bold")
    plt.ylabel("Average Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_fig(title)


def claims_by_gender_marital(df: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 6))
    sns.boxplot(x="gender", y="claim_amount", hue="marital_status", data=df, palette="Set2")
    title = "Claim Amount Distribution by Gender & Marital Status"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Gender")
    plt.ylabel("Claim Amount (USD)")
    plt.legend(title="Marital Status")
    save_fig(title)


def claims_by_income_quintile(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["income_bin"] = pd.qcut(df["household_income"], q=5, labels=["Q1", "Q2", "Q3", "Q4", "Q5"])
    plt.figure(figsize=(10, 6))
    sns.boxplot(x="income_bin", y="claim_amount", hue="income_bin", data=df, palette="coolwarm", legend=False)
    title = "Claim Amount Distribution by Income Quintile"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Household Income Quintile", fontsize=12, fontweight="bold")
    plt.ylabel("Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.tight_layout()
    save_fig(title)
    return df


def claim_frequency_distribution(df: pd.DataFrame) -> None:
    freq_counts = df["claim_freq"].value_counts().sort_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(x=freq_counts.index, y=freq_counts.values, hue=freq_counts.index, palette="Oranges", legend=False)
    title = "Distribution of Claim Frequency"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Number of Claims", fontsize=12, fontweight="bold")
    plt.ylabel("Count of Policyholders", fontsize=12, fontweight="bold")
    plt.tight_layout()
    save_fig(title)


def claims_by_age_group(df: pd.DataFrame) -> None:
    age_group_claims = df.groupby("age_group")["claim_amount"].mean().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=age_group_claims.index, y=age_group_claims.values, hue=age_group_claims.index, palette="Purples", legend=False)
    title = "Average Claim Amount by Age Group"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Age Group", fontsize=12, fontweight="bold")
    plt.ylabel("Average Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.tight_layout()
    save_fig(title)


def top_car_makes_total(df: pd.DataFrame) -> None:
    car_make_claims = df.groupby("car_make")["claim_amount"].sum().nlargest(10)
    plt.figure(figsize=(12, 6))
    sns.barplot(x=car_make_claims.index, y=car_make_claims.values, hue=car_make_claims.index, palette="Reds", legend=False)
    title = "Top 10 Car Makes by Total Claim Amount"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Car Make", fontsize=12, fontweight="bold")
    plt.ylabel("Total Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_fig(title)


def pareto_analysis(df: pd.DataFrame) -> float:
    customer_claims = df.groupby("id")["claim_amount"].sum().sort_values(ascending=False)
    cumulative_share = customer_claims.cumsum() / customer_claims.sum()

    pareto_cutoff = (cumulative_share >= 0.8).idxmax()
    pareto_rank = customer_claims.index.get_loc(pareto_cutoff) + 1
    pareto_pct = pareto_rank / len(customer_claims) * 100

    plt.figure(figsize=(10, 6))
    plt.plot(range(1, len(customer_claims) + 1), cumulative_share, color="#ff7f0e", linewidth=2, label="Cumulative Claim Share")
    plt.axhline(0.8, color="red", linestyle="--", label="80% Threshold")
    plt.axvline(pareto_rank, color="blue", linestyle="--", label=f"Cutoff at {pareto_pct:.2f}% customers")
    plt.text(pareto_rank, 0.82, f"{pareto_pct:.2f}% customers \u2192 80%", color="blue", fontsize=10)

    title = "Pareto Analysis Customer Claim Concentration"
    plt.title("Pareto Analysis: Customer Claim Concentration", fontsize=16, fontweight="bold")
    plt.xlabel("Customer Rank (sorted by claim amount)", fontsize=12, fontweight="bold")
    plt.ylabel("Cumulative Claim Share", fontsize=12, fontweight="bold")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.tight_layout()
    save_fig(title)

    print(f" Insight: Top {pareto_rank} customers (~{pareto_pct:.2f}% of all) contribute 80% of claims.")
    return pareto_pct


def claims_by_coverage_zone_avg(df: pd.DataFrame) -> None:
    zone_risk = df.groupby("coverage_zone")[["claim_amount", "claim_freq"]].mean().sort_values("claim_amount", ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=zone_risk.index, y=zone_risk["claim_amount"], hue=zone_risk.index, palette="Blues", legend=False)
    title = "Average Claim Amount by Coverage Zone"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Coverage Zone", fontsize=12, fontweight="bold")
    plt.ylabel("Avg Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_fig(title)


def claims_by_education_distribution(df: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 6))
    sns.boxplot(x="education", y="claim_amount", hue="education", data=df, palette="Set2", legend=False)
    title = "Claim Amount Distribution by Education Level"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Education Level", fontsize=12, fontweight="bold")
    plt.ylabel("Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_fig(title)


def claim_income_ratio_density(df: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 6))
    plt.hexbin(df["household_income"], df["claim_income_ratio"], gridsize=40, cmap="coolwarm", alpha=0.7)
    plt.colorbar(label="Density")
    title = "Claim-to-Income Ratio Density"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Household Income (USD)", fontsize=12, fontweight="bold")
    plt.ylabel("Claim-to-Income Ratio", fontsize=12, fontweight="bold")
    plt.tight_layout()
    save_fig(title)


def top_car_makes_avg(df: pd.DataFrame) -> None:
    car_make_claims = df.groupby("car_make")["claim_amount"].mean().nlargest(10)
    plt.figure(figsize=(12, 6))
    sns.barplot(x=car_make_claims.index, y=car_make_claims.values, hue=car_make_claims.index, palette="Reds", legend=False)
    title = "Top 10 Car Makes by Average Claim Amount"
    plt.title(title, fontsize=16, fontweight="bold")
    plt.xlabel("Car Make", fontsize=12, fontweight="bold")
    plt.ylabel("Avg Claim Amount (USD)", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_fig(title)


def run_all(df: pd.DataFrame) -> None:
    claim_amount_distribution(df)
    claims_by_coverage_zone_total(df)
    claims_by_education(df)
    claims_by_gender_marital(df)
    df = claims_by_income_quintile(df)
    claim_frequency_distribution(df)
    claims_by_age_group(df)
    top_car_makes_total(df)
    pareto_analysis(df)
    claims_by_coverage_zone_avg(df)
    claims_by_education_distribution(df)
    claim_income_ratio_density(df)
    top_car_makes_avg(df)
    print(f"\n All 13 EDA charts saved to {EDA_IMAGE_DIR}")


if __name__ == "__main__":
    df = pd.read_csv(CLEANED_PATH)
    run_all(df)
