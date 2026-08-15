# ML Model Performance Summary — Insurance Claims Analysis

**Dataset:** 37,542 policyholders, 16 raw fields (demographics, vehicle, coverage zone, claim amount, claim frequency)

## TL;DR

The predictive models (claim risk classification, claim severity regression) show **no meaningful predictive power** on this dataset. This is reported transparently rather than tuned or cherry-picked to look better — a rules-based segmentation and scoring approach was built instead, and *that* is genuinely business-usable.

---

## 1. Claim Risk Classification — predicting who will file a claim

| Model | AUC | Accuracy | vs. Majority-Class Baseline (72.5%) |
|---|---|---|---|
| Logistic Regression | 0.499 | 50.3% | Worse than baseline |
| Gradient Boosting | 0.507 | 72.5% | Ties baseline (predicts "no claim" for everyone) |

**AUC ≈ 0.50 means both models perform at the level of a coin flip.** The Gradient Boosting model's 72.5% accuracy is misleading on its own — it achieves that purely by predicting "no claim" for every single customer (see the 0.00 recall on the claim class in the classification report), which is exactly what the majority-class baseline does. Neither model has learned anything.

**Why:** a correlation matrix across every numeric feature (age, vehicle age, household income, kids driving) against `claim_freq` shows every |r| < 0.01. Claim rate is ~27.5% ± 1 percentage point across *every* category tested — coverage zone, education, gender, marital status, parent status, car use. There is no subgroup in this data that claims meaningfully more or less than any other.

## 2. Claim Severity Regression — predicting claim dollar amount

| Model | R² | MAE | RMSE |
|---|---|---|---|
| Linear Regression | 0.002 | $2,419.69 | $2,802.69 |
| Gradient Boosting | -0.003 | $2,428.66 | $2,809.05 |

R² near zero (Gradient Boosting is even slightly negative, meaning it does marginally worse than just predicting the mean for everyone) confirms the same pattern: claim amount is not explained by any available feature. This lines up with the EDA notebook's own finding that claim amounts hover around $5,000 and stay flat across coverage zone, education, age group, gender, marital status, and income quintile.

## 3. Why this happens

Two realistic explanations, and this project doesn't have the data to distinguish between them:
- **The dataset's `claim_amount`/`claim_freq` fields are randomly generated** for demo/practice purposes (common in public "insurance" Kaggle-style datasets), independent of every other column.
- **The real drivers of claims aren't in this dataset at all** — actual auto insurance risk models rely on driving record/violations, prior claims history, credit-based insurance score, annual mileage, and telematics data, none of which are present here.

Either way, building a "confident" risk model on these fields would misrepresent the data to a client.

## 4. What was built instead — segmentation & scoring (unsupervised, no signal required)

Unlike the predictive models above, clustering and rule-based scoring don't need a demonstrated relationship to a future outcome to be useful — they group and rank customers on their **actual, already-known** profile and claims history, which underwriting/marketing teams can act on directly.

### Customer Segmentation (K-Means, k=4, silhouette=0.19)

| Segment | % of Base | Avg. Claim Freq | Avg. Claim Amount | Business Read |
|---|---|---|---|---|
| Low-Risk / Low-Severity | 40.2% | 0.2 | $2,561 | Best retention/loyalty targets |
| Low-Frequency, High-Severity | 38.7% | 0.2 | $7,546 | Rare but expensive claims — reserve planning |
| High-Frequency Repeat Claimants | 11.0% | 3.1 | $4,989 | Priority underwriting review — files ~15x more often |
| Family / Teen-Driver Exposure | 10.1% | 0.3 | $5,011 | Avg. 2.2 kids driving — teen-driver rider upsell opportunity |

### Pareto Concentration
**55.5% of customers account for 80% of total claim dollars** — a moderate, not extreme, concentration. This means claims cost is broadly spread across the customer base rather than driven by a small tail, which itself is a useful (if less dramatic) underwriting finding.

### Risk-Adjusted Value Score
A transparent, auditable rule — `household_income − (claim_amount × claim_freq)` — used to bucket customers into four value tiers (Top Value → Review). Deliberately not a black-box model: since the ML approach above has no real predictive power, a scoring rule an underwriter can inspect and override is more honest and more production-ready than a coin-flip classifier dressed up with a high accuracy number.

---

## Recommendation for the client

1. **Don't deploy the classification/regression models for underwriting decisions** — they add no value over guessing.
2. **Do use the segment labels and value tiers** for marketing (retention offers to Low-Risk segment, teen-driver rider campaigns to Segment 3) and for flagging the High-Frequency segment for manual underwriting review.
3. **To build a genuinely predictive risk model**, the client would need to supply data this dataset doesn't have: driving violation history, prior insurer claims history, annual mileage, or telematics.
