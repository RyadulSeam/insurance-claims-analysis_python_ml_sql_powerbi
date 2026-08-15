# Conclusion Summary — Insurance Claims Risk Analytics

**Prepared by **Ryadul Seam** — Data Analytics & Power BI Consultant, Founder of Seam Analytics**

---

## Project Overview

This project delivers an end-to-end analytics pipeline for an auto insurance policy dataset covering **37,542 policyholders** — from raw data ingestion through cleaning, exploratory analysis, predictive modeling, and business-ready customer scoring.

**Pipeline:** ETL → PostgreSQL → EDA → Machine Learning → Power BI

The goal was to answer two questions for the client: *can we predict which customers will file claims and how much they'll cost*, and *if not, what can we still do with this data to support underwriting and marketing decisions*.

---

## Key EDA Findings

- **Claim amounts are flat across every segment.** Coverage zone, education level, gender, marital status, age group, and income quintile all show average claim amounts clustering tightly around **$5,000**, with no segment standing out as meaningfully higher- or lower-risk.
- **27.5% of policyholders have filed at least one claim**, with claim frequency dropping off sharply after the first (5,912 customers with 1 claim vs. 1,438 with 4).
- **Claim cost concentration is moderate, not extreme.** 55.5% of customers account for 80% of total claim dollars — costs are broadly spread across the base rather than driven by a small tail of outliers.
- **Ford and Chevrolet generate the highest total claim volume** ($16M and $14.5M respectively), though this reflects fleet size/popularity more than per-vehicle risk — Hillman, Holden, and Corbin top the list by *average* claim amount instead.

---

## Machine Learning Results — Reported Honestly

Two predictive models were built and evaluated. Both are reported here with their actual performance, not a rounded-up or cherry-picked version:

| Model | Target | Metric | Result | Verdict |
|---|---|---|---|---|
| Logistic Regression | Will file a claim (yes/no) | AUC | 0.499 | No predictive signal |
| Gradient Boosting | Will file a claim (yes/no) | AUC | 0.507 | No predictive signal |
| Linear Regression | Claim amount ($) | R² | 0.002 | No predictive signal |
| Gradient Boosting | Claim amount ($) | R² | -0.003 | No predictive signal |

**Why:** a full correlation check across every available feature (age, vehicle age, household income, kids driving, coverage zone, education, gender, marital status, car use) against claim frequency and claim amount showed every relationship below |r| = 0.01. Claim rate sits at ~27.5% ± 1 percentage point in *every single subgroup* tested. The dataset's claim fields carry no relationship to the demographic and vehicle attributes available — most likely because real underwriting risk depends on data this dataset doesn't include (driving violation history, prior claims, telematics, credit-based insurance score).

This result is disclosed transparently rather than masked, in line with the standard applied across every project in this portfolio: a model's real performance matters more than a polished number.

---

## What Was Delivered Instead: Segmentation & Scoring

Because prediction wasn't viable on this data, the project pivoted to **descriptive, rules-based tools** that don't require a demonstrated predictive relationship to be useful — they group and rank customers on data that's already known.

### Customer Segmentation (K-Means, k=4)

| Segment | % of Base | Avg. Claim Freq | Avg. Claim Amount | Action |
|---|---|---|---|---|
| Low-Risk / Low-Severity | 40.2% | 0.2 | $2,561 | Retention & loyalty targeting |
| Low-Frequency, High-Severity | 38.7% | 0.2 | $7,546 | Reserve planning |
| High-Frequency Repeat Claimants | 11.0% | 3.1 | $4,989 | Priority underwriting review |
| Family / Teen-Driver Exposure | 10.1% | 0.3 | $5,011 | Teen-driver rider upsell |

### Risk-Adjusted Value Score

A transparent scoring rule — `household_income − (claim_amount × claim_freq)` — buckets every customer into four value tiers. Deliberately rule-based rather than a black-box model: since the ML models above carry no real predictive power, a score an underwriter can inspect and override is more production-ready than a coin-flip classifier dressed up with a headline accuracy number.

---

## Business Recommendations

1. **Do not deploy the classification or regression models for underwriting** — they perform no better than guessing and would misrepresent risk to decision-makers.
2. **Use the customer segments for targeted action:** flag the High-Frequency Repeat Claimants segment (11% of base, ~15x the claim frequency of other segments) for manual underwriting review; target the Family/Teen-Driver segment with a teen-driver rider product; use the Low-Risk segment for retention offers.
3. **To build a genuinely predictive risk model**, the client needs data this dataset doesn't have — driving violation history, prior-insurer claims history, annual mileage, or telematics data would all materially improve model performance.
4. **The Power BI dashboard** built on top of this pipeline surfaces the segment and value-tier breakdowns for ongoing monitoring by underwriting and marketing teams.

---

## Tech Stack

`Python` · `Pandas` · `NumPy` · `Scikit-learn` · `Matplotlib` · `Seaborn` · `PostgreSQL` · `SQLAlchemy` · `Power BI` · `DAX`

---

## About This Project

This analysis was completed as part of the Seam Analytics portfolio, built on the same standard applied across every project: honest reporting of model limitations over inflated performance claims, and a focus on delivering something the client can actually act on — even when the "obvious" predictive approach doesn't pan out.

**Ryadul Seam** — Data Analytics & Power BI Consultant, Founder of Seam Analytics

📧 ryadulisla@gmail.com · 

🔗 [linkedin.com/in/ryadulseam-data](https://linkedin.com/in/ryadulseam-data) · 

💻 [github.com/RyadulSeam](https://github.com/RyadulSeam)
