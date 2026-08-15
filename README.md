# 🛡️ Insurance Claims & Policy Insights — Risk Analytics & Underwriting Decision Support

**End-to-End Auto Insurance Claims Analytics System — From Failed Prediction to Actionable Underwriting Intelligence**

![Dashboard Overview](dashboard_images/overview_of_total_calim_amount.png)

Analyzing **37,541 auto insurance policies** and **$187.8M in claim exposure** to test whether claims can be predicted from demographic and vehicle data — and, when they can't, to build a transparent, rules-based segmentation and scoring system underwriting and marketing teams can actually use — using **Python, PostgreSQL, Machine Learning, and Power BI**.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Business Problem](#-business-problem)
- [Dataset](#-dataset)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Pipeline Workflow](#-pipeline-workflow)
- [Data Cleaning & Feature Engineering](#-data-cleaning--feature-engineering)
- [SQL Analysis Highlights](#-sql-analysis-highlights)
- [Power BI Dashboard](#-power-bi-dashboard)
- [Key Insights](#-key-insights)
- [Machine Learning Models](#-machine-learning-models)
- [From Prediction to Action: Segmentation & Scoring](#-from-prediction-to-action-segmentation--scoring)
- [Getting Started](#-getting-started)
- [Reports](#-reports)
- [Limitations](#-limitations)
- [Final Recommendations](#-final-recommendations)
- [Author & Contact](#-author--contact)
- [License](#-license)

---

## 📌 Project Overview

This project analyzes **37,541 auto insurance policies**, covering policyholder demographics, vehicle attributes, coverage zone, and claim history, to answer a question every insurance analytics engagement eventually has to face head-on: **can claims actually be predicted from the data on hand — and if not, what's still worth building?**

The project follows a complete analytics lifecycle — raw CSV ingestion, PostgreSQL warehousing, exploratory analysis, predictive modeling, and a polished, interactive Power BI dashboard — delivered alongside an executive summary, a model-performance write-up, and a stakeholder presentation.

**Key result:** Four separate models (two classifiers, two regressors) were built to predict claim occurrence and claim severity. All four scored at or near random chance — **AUC ≈ 0.50** and **R² ≈ 0**, with every feature/target correlation below **|r| = 0.01**. Rather than dress that result up, it's reported as-is, and the project pivots to what the data *can* support: **K-Means customer segmentation** and a **transparent Risk-Adjusted Value Score**, both delivered live inside the Power BI dashboard for ongoing underwriting and marketing use.

📄 Full narrative available in `reports/executive_summary.md`, `notebooks/conclusion_summary.md`, and `reports/model_performance_summary.md`

---

## 💼 Business Problem

An auto insurer wants to know whether its existing policyholder data — age, vehicle, coverage zone, education, marital status, household income — is enough to predict who will file a claim and how much it will cost. That's the difference between pricing risk accurately and pricing it blind. Three questions drive the analysis:

1. Can claim occurrence and claim severity be predicted from the demographic and vehicle attributes already on file — and if the models say no, is that a modeling problem or a data problem?
2. If prediction isn't viable, what alternative — segmentation, scoring, rules — can still support underwriting review, retention, and cross-sell decisions today?
3. Where is claims cost actually concentrated (vehicle use, geography, car make, education), and does that concentration point toward any pricing action?

---

## 🗃️ Dataset

- **Source:** Auto insurance policyholder dataset (demographic, vehicle, and claims history)
- **Scope:** 37,541–37,542 policy records statewide
- **Key Columns:** ID, BirthDate, Car Color, Car Make, Car Model, Car Use, Car Year, Coverage Zone, Education, Gender, Marital Status, Parent, Claim Amount, Claim Freq, Household Income, Kids Driving
- **Processed Versions:** Cleaned, type-cast, and feature-engineered dataset stored in `data/cleaned_data/insurance_cleaned.csv`

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| Database | PostgreSQL |
| ETL & Analysis | Python (pandas, numpy) |
| Machine Learning | scikit-learn (LogisticRegression, GradientBoostingClassifier, LinearRegression, GradientBoostingRegressor, KMeans) |
| Visualization (EDA) | matplotlib, seaborn |
| BI Dashboard | Power BI (Power Query, DAX, Field Parameters) |
| Data Modeling | Relational schema with custom DAX measures |
| Others | Git, GitHub, python-dotenv, SQLAlchemy, psycopg2 |

---

## 🗂️ Project Structure

```bash
insurance-claims-analysis_python_ml_sql_powerbi/
│   .gitignore
│   LICENSE
│   README.md
│
├───dashboard_images                                        # Power BI page exports
│       details.png
│       overview_of_total_calim_amount.png
│       overview_of_total_policy.png
│       overview_with_drill_through.png
│
├───data
│   ├───cleaned_data                                         # Cleaned, feature-engineered CSV
│   │       insurance_cleaned.csv
│   │
│   └───raw_data                                             # Original source CSV
│           insurance_policies_data.csv
│
├───dax
│       measures.dax                                         # Power BI DAX measures
│
├───notebooks                                                # Consolidated analysis notebook + business summary
│   │   conclusion_summary.md
│   │   Insurance_claims_analysis.ipynb
│   │
│   └───eda_images                                           # 13 EDA charts
│           Average Claim Amount by Age Group.png
│           Average Claim Amount by Coverage Zone.png
│           Average Claim Amount by Education Level.png
│           Claim Amount Distribution by Gender & Marital Status.png
│           Claim Amount Distribution by Income Quintile.png
│           Claim-to-Income Ratio Density.png
│           Distribution of Claim Amounts.png
│           Distribution of Claim Frequency.png
│           Claim Amount Distribution by Education Level.png
│           Pareto Analysis Customer Claim Concentration.png
│           Top 10 Car Makes by Average Claim Amount.png
│           Top 10 Car Makes by Total Claim Amount.png
│           Total Claims by Coverage Zone.png
│
├───reports
│   │   executive_summary.md
│   │   model_performance_summary.md
│   │   project_presentation.pdf
│   │
│   └───model_output                                         # Segmentation & scoring outputs → feeds Power BI
│           customer_risk_scores.csv
│           customer_segments.csv
│           segment_profiles.csv
│
├───scripts                                                  # Sequential ETL → ML → segmentation pipeline
│       01_etl_pipeline.py
│       02_eda_visualizations.py
│       03_feature_preparation.py
│       04_claim_risk_classification.py
│       05_claim_severity_regression.py
│       06_customer_segmentation.py
│       07_risk_scoring_and_pareto.py
│       08_postgresql_upload.py
│       requirements.txt
│
└───sql                                                      # Full analytical query set + business playbook
        how_to_use_these_queries_to_grow_your_business.md
        sql_queries.sql
```

---

## 🔄 Pipeline Workflow

```
Raw CSV (37,541 policyholders)
        │
        ▼
  01_etl_pipeline.py         → cleans columns, fixes types, engineers age/age_group/claim_income_ratio
        │
        ▼
  02_eda_visualizations.py   → 13 exploratory charts: distributions, coverage zone, education, income quintile, Pareto
        │
        ▼
  03_feature_preparation.py  → adds vehicle_age + has_claim target, shared by every downstream ML script
        │
        ├──▶ 04_claim_risk_classification.py   (Logistic Regression + Gradient Boosting → AUC ≈ 0.50)
        ├──▶ 05_claim_severity_regression.py   (Linear Regression + Gradient Boosting → R² ≈ 0)
        ├──▶ 06_customer_segmentation.py       (K-Means, k=4 → 4 actionable segments)
        └──▶ 07_risk_scoring_and_pareto.py     (Pareto concentration + Risk-Adjusted Value Score)
        │
        ▼
  08_postgresql_upload.py    → loads cleaned data into PostgreSQL
        │
        ▼
  PostgreSQL                 → sql_queries.sql (KPIs, dimensional drivers, pricing & value-tier analysis)
        │
        ▼
  Power BI                   → measures.dax + segment/score lookup tables → Executive Summary & Presentation
```

---

## 🧹 Data Cleaning & Feature Engineering

- Standardized column names (lowercase, underscores, stripped punctuation)
- Filled missing categorical fields with `"Unknown"` and missing numeric fields with `0` rather than dropping records
- Type-cast `BirthDate` to datetime, `Claim Amount`/`Household Income` to float, `Claim Freq`/`Kids Driving` to int
- Corrected a categorical inconsistency (`"Seperated"` → `"Separated"`) in Marital Status
- Engineered `age` and a six-bin `age_group` (15–25 through 66–75) from birthdate
- Engineered `claim_income_ratio` (claim amount ÷ household income) and a four-tier `risk_category` (No Claims / Low / Medium / High) from claim frequency
- Added `vehicle_age` and the binary `has_claim` modeling target during feature preparation, kept separate from the ETL step so every downstream script shares one consistent definition

---

## 📊 SQL Analysis Highlights

The `sql/sql_queries.sql` file contains a modular query set covering:

- Core portfolio KPIs (total policies, total/average claim amount, claim frequency, claims by gender)
- Dimensional claim drivers by age group, car make, car use, coverage zone, education, and kids-driving category
- High-risk / unprofitable segment identification and a multi-dimensional pricing opportunity matrix
- Percentile-based loss ratio and claim concentration (Pareto) analysis
- Customer Lifetime Value ranking, value-tier analysis, and risk-adjusted profitability by segment
- Cross-sell propensity scoring and an Ideal Customer Profile query for acquisition targeting
- Churn-risk scoring to flag high-frequency, lower-value customers for retention outreach
- Year-over-year claim trend and vehicle-year cohort performance

A full business playbook mapping each query group to a concrete growth action lives in `sql/how_to_use_these_queries_to_grow_your_business.md`.

---

## 📈 Power BI Dashboard

A two-page interactive dashboard (`Overview` and `Details`) styled in navy-and-teal pulled directly from the client brand — designed first in Figma, then rebuilt pixel-for-pixel in Power BI — with a global left-hand filter panel (Car Model, Car Color, Gender, Marital Status) synced across both pages:

- **Overview** — Six headline KPI cards (Total Policies, Total Claim Amount, Average Claim Amount, Claim Frequency, Male Claims, Female Claims) above six dynamic charts (age group, car make, car use, coverage zone, year, kids-driving category, education) plus a claim-amount cross-tab by education × marital status. A **"Select Measure"** field parameter instantly toggles every chart and chart title between **Total Claim Amount** and **Total Policies** — one page answering two different business questions.
- **Drill-Through** — clicking any bar (e.g., a specific age group) surfaces a custom tooltip with the exact figure, then drills straight into the row-level **Details** page filtered to that segment.
- **Details** — the full policy-level grain: every policyholder record with ID, age, car color, model, make, use, year, claim amount, claim frequency, coverage zone, education, gender, household income, kids-driving category, and marital status.

| Overview (Claim Amount) | Overview (Policies) |
|---|---|
| ![Overview – Claim Amount](dashboard_images/overview_of_total_calim_amount.png) | ![Overview – Policies](dashboard_images/overview_of_total_policy.png) |

| Drill-Through | Details |
|---|---|
| ![Drill-Through](dashboard_images/overview_with_drill_through.png) | ![Details](dashboard_images/details.png) |

Core measures — `Total Claim Amount`, `Total Policies`, `Average Claim Amount`, `Claim Frequency`, `Claims Distribution – Male`, `Claims Distribution – Female`, and the `Select Measure` field parameter — are defined in `dax/measures.dax`, alongside the `Age Group` and `Kids Driving Category` calculated columns.

📽️ Full presentation deck: `reports/project_presentation.pdf`

---

## 🔍 Key Insights

- **Commercial-use vehicles drive 80.1% of total claim dollars** ($150.4M) against just 19.9% ($37.4M) for private use — despite roughly even policy counts across use types, commercial risk exposure is dramatically higher.
- **Claim volume is essentially flat by coverage zone** — Urban, Highly Urban, Rural, Suburban, and Highly Rural all sit within a tight **$37.3M–$38.2M band**, meaning geography alone isn't a meaningful risk differentiator in this book.
- **Ford and Chevrolet account for $31.4M combined** in total claim dollars — more a function of fleet size and popularity than per-vehicle risk; by *average* claim amount, Hillman, Holden, and Corbin top the list instead.
- **Bachelor's degree holders represent half the claim book** ($94.02M, 50.06%), with High School close behind at $51.8M (27.58%) — a useful lens for tailoring product messaging by education segment.
- **Claims with no child drivers dominate the portfolio** ($134M), dropping off sharply as kids-driving count rises — consistent with most policies not carrying added teen-driver risk.
- **A clear structural shift appears around 1990–2000** in the claims-by-year trend, reflecting portfolio growth over time rather than a risk event.
- **Claim cost concentration is moderate, not extreme:** 55.5% of customers account for 80% of total claim dollars — cost is broadly spread across the base rather than driven by a small tail of outliers.

Full strategic recommendations are available in `reports/executive_summary.md`.

---

## 🤖 Machine Learning Models

Four predictive models were built and evaluated — and every one of them is reported here with its **actual** performance, not a rounded-up or cherry-picked version.

| Model | Target | Metric | Result | Verdict |
|---|---|---|---|---|
| Logistic Regression | Will file a claim (yes/no) | AUC | 0.499 | No predictive signal — coin flip |
| Gradient Boosting | Will file a claim (yes/no) | AUC | 0.507 | No predictive signal — predicts "no claim" for everyone |
| Linear Regression | Claim amount ($) | R² | 0.002 | No predictive signal |
| Gradient Boosting | Claim amount ($) | R² | -0.003 | Worse than predicting the average |

**Why:** a full correlation check across every available feature (age, vehicle age, household income, kids driving, coverage zone, education, gender, marital status, car use) against claim frequency and claim amount showed every relationship below **|r| = 0.01**. Claim rate sits at ~27.5% ± 1 percentage point in *every single subgroup* tested. Either the claim fields in this dataset are independent of the demographic/vehicle attributes by construction, or — more likely for a production insurer — the real drivers of risk simply aren't present here: **driving violation history, prior claims history, telematics data, and credit-based insurance score.**

This result is disclosed transparently rather than masked, in line with the standard applied across every project in this portfolio: a model's real performance matters more than a polished number.

Scripts: `scripts/04_claim_risk_classification.py` · `05_claim_severity_regression.py` — full write-up in `reports/model_performance_summary.md`

---

## 🔁 From Prediction to Action: Segmentation & Scoring

Because prediction wasn't viable on this data, the project pivoted to **descriptive, rules-based tools** that don't require a demonstrated predictive relationship to be useful — they group and rank customers on data that's already known, and both are delivered as lookup tables ready to plug into the Power BI model.

### Customer Segmentation (K-Means, k=4, silhouette = 0.19)

| Segment | % of Base | Avg. Claim Freq | Avg. Claim Amount | Recommended Action |
|---|---|---|---|---|
| Low-Risk / Low-Severity | 40.2% | 0.2 | $2,561 | Retention & loyalty targeting |
| Low-Frequency, High-Severity | 38.7% | 0.2 | $7,546 | Reserve planning — rare but costly |
| High-Frequency Repeat Claimants | 11.0% | 3.1 | $4,989 | Priority underwriting review — files ~15x more often |
| Family / Teen-Driver Exposure | 10.1% | 0.3 | $5,011 | Teen-driver rider upsell (avg. 2.2 kids driving) |

### Risk-Adjusted Value Score

A transparent scoring rule — `household_income − (claim_amount × claim_freq)` — buckets every customer into four value tiers (Top Value → Preferred → Standard → Review). Deliberately rule-based rather than a black-box model: since the ML models above carry no real predictive power, a score an underwriter can inspect and override is more honest and more production-ready than a coin-flip classifier dressed up with a headline accuracy number.

### Pareto Concentration

**55.5% of customers account for 80% of total claim dollars** — confirming the moderate (not extreme) concentration seen in the EDA, and pointing claims management and fraud-review effort toward a defined, sizeable segment rather than a tiny outlier tail.

Scripts: `scripts/06_customer_segmentation.py` · `07_risk_scoring_and_pareto.py` → outputs: `reports/model_output/segment_profiles.csv`, `customer_segments.csv`, `customer_risk_scores.csv`

---

## ⚙️ Getting Started

### Prerequisites

**Required:**
- Python 3.11+ ![Python](https://img.shields.io/badge/Python-3.11+-blue)
- PostgreSQL (local or hosted) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue)
- Power BI Desktop (to open/edit the dashboard) ![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)

**Recommended Tools:**
- VS Code (with Python extension)
- Jupyter Notebook (for exploratory analysis)
- Git & GitHub

### Install Dependencies

```bash
git clone https://github.com/RyadulSeam/insurance-claims-analysis_python_ml_sql_powerbi.git
cd insurance-claims-analysis_python_ml_sql_powerbi
pip install -r scripts/requirements.txt
```

### Configure the Database

Create a `.env` file in the project root with your PostgreSQL credentials:

```
DB_USERNAME=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
```

### Run the Pipeline

```bash
cd scripts
python 01_etl_pipeline.py
python 02_eda_visualizations.py
python 03_feature_preparation.py
python 04_claim_risk_classification.py
python 05_claim_severity_regression.py
python 06_customer_segmentation.py
python 07_risk_scoring_and_pareto.py
python 08_postgresql_upload.py
```

> **Note:** Then run `sql/sql_queries.sql` against the loaded PostgreSQL table to reproduce the KPIs, pricing opportunity matrix, and value-tier scores feeding the dashboard, and open the Power BI file to explore it interactively.

### View the Dashboard

Explore the static page exports in `dashboard_images/`, or open the SQL queries and DAX measures directly to see the logic behind the dashboard.

The `.pbix` file itself isn't shared publicly, to prevent unauthorized reuse (a live file can too easily be re-uploaded under someone else's name). If you're an insurer, MGA, or underwriting team looking for a similar dashboard, ETL pipeline, or honest predictive-modeling assessment built on **your own** operational data, reach out via [LinkedIn](https://www.linkedin.com/in/ryadulseam-data) or email — I build these end-to-end for insurance, retail, and logistics teams.

---

## 📁 Reports

- 📄 **[Executive Summary](reports/executive_summary.md)** — strategic overview and business recommendations
- 📊 **[Project Presentation](reports/project_presentation.pdf)** — stakeholder-facing case study ("When Machine Learning Fails to Predict Risk")
- 🗒️ **[Conclusion Summary](notebooks/conclusion_summary.md)** — full analytical narrative
- 🧪 **[Model Performance Summary](reports/model_performance_summary.md)** — detailed ML results and honest performance breakdown
- 💰 **[SQL Business Playbook](sql/how_to_use_these_queries_to_grow_your_business.md)** — how to turn each query group into a growth action

---

## ⚠️ Limitations

- The predictive classification and regression models show no meaningful signal on this dataset (AUC ≈ 0.50, R² ≈ 0) and **should not be deployed for underwriting decisions** — they perform no better than guessing.
- The dataset does not include the fields that typically drive real auto-insurance risk (driving violation history, prior claims history, telematics data, credit-based insurance score); a genuinely predictive model would require the client to supply this data.
- K-Means segmentation (silhouette = 0.19) reflects moderate, not sharply distinct, cluster separation — segments are directionally useful but should be validated against business judgment before large-scale rollout.
- The Risk-Adjusted Value Score is a simple, transparent heuristic, not a fitted or backtested pricing model — it's designed to be inspected and overridden by an underwriter, not run autonomously.
- All ML models are exploratory/demonstrative and have not been validated on out-of-sample or out-of-time data — a required next step before any production use.

---

## ✅ Final Recommendations

- **Do not deploy the classification or regression models for underwriting** — they add no value over guessing and would misrepresent risk to decision-makers.
- **Flag the High-Frequency Repeat Claimants segment** (11% of base, ~15x the claim frequency of the rest of the book) for manual underwriting review.
- **Launch a teen-driver rider product** targeted at the Family / Teen-Driver Exposure segment (10.1% of base, avg. 2.2 kids driving).
- **Use the Low-Risk / Low-Severity segment** (40.2% of base) for retention and loyalty offers — the strongest segment to protect.
- **Factor the Low-Frequency, High-Severity segment** (38.7% of base, avg. $7,546 per claim) into reserve planning rather than pricing action, since these events are rare but costly.
- **To build a genuinely predictive risk model**, invest in acquiring driving violation history, prior-insurer claims history, annual mileage, or telematics data — none of which exist in the current dataset.
- **Adopt the Risk-Adjusted Value Score and segment table as a standing monthly review** alongside the dashboard, per the cadence laid out in `sql/how_to_use_these_queries_to_grow_your_business.md`.

---

## 👤 Author & Contact

**Ryadul Seam**

**Data Analytics & Power BI Consultant | Founder @ SEAM ANALYTICS**

I help Insurance, Retail, and Logistics teams turn raw operational data into clear, actionable business insights — from ETL pipelines and honest predictive-modeling assessments to interactive Power BI dashboards like this one, built on your own operational data.

- 📧 Email: [ryadulisla@gmail.com](mailto:ryadulisla@gmail.com)
- 🔗 LinkedIn: [linkedin.com/in/ryadulseam-data](https://www.linkedin.com/in/ryadulseam-data)
- 🔗 Portfolio: [Ryadul Seam | Data Analyst | Portfolio](https://substantial-vole-da7.notion.site/Ryadul-Seam-Data-Analyst-Portfolio-2d8fd4f37d128056b5aeeee355a325fe)

Feel free to connect or reach out to collaborate on your next analytics project.

---

## 📄 License ![License](https://img.shields.io/badge/License-MIT-green)

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">Built with 🛡️ for honest, decision-ready insurance analytics<br>⭐ Star this repo if you found it useful!</p>