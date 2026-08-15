# How to Use These SQL Queries to Grow Your Business

**Project: Insurance Claims & Policy Insights**  
**Developed by: **Ryadul Seam** — Data Analytics & Power BI Consultant, Founder of Seam Analytics** 
**Database Table:** `insurance_policies_data`  
**Purpose:** Turn data insights into actionable growth strategies

---

## Introduction

This document explains **how to interpret and act on** the SQL queries in the Insurance Claims & Policy Insights project.

Each section maps specific queries to clear business questions and recommended actions so you (or your client) can move from analysis to profitable growth.

The queries are designed to answer four core growth questions:

1. **Who** are our most valuable (and most risky) customers?
2. **Where** should we adjust pricing and underwriting?
3. **What** segments offer the best cross-sell, upsell, and acquisition opportunities?
4. **How** should we intervene to improve retention and reduce loss ratio?

---

## 1. Start with the Big Picture (Portfolio KPIs)

### Queries Used
- Total Policies
- Total Claim Amount
- Average Claim Amount
- Claim Frequency
- Male Claims / Female Claims

### What These Tell You

| Metric                  | What It Means                              | Healthy Benchmark (Example)      |
|-------------------------|--------------------------------------------|----------------------------------|
| Total Policies          | Size of the insured book                   | Track month-over-month growth    |
| Total Claim Amount      | Overall claims cost                        | Monitor against premium income   |
| Average Claim Amount    | Severity of claims                         | Aim to stabilize or reduce       |
| Claim Frequency         | How often claims occur                     | Lower is better (target < 0.6)   |
| Male vs Female Claims   | Gender distribution of claim activity      | Check for unexpected imbalance   |

### Growth Actions
- If **Claim Frequency is rising** → Review underwriting guidelines and high-risk segments.
- If **Average Claim Amount is increasing** → Investigate severity drivers (vehicle type, zone, age group).
- If one gender shows significantly higher claims → Explore targeted risk education or pricing adjustments.

---

## 2. Understand Dimensional Drivers (Where Claims Concentrate)

### Queries Used
- Total Claim Amount by Age Group
- Total Claim Amount by Car Make
- Total Claim Amount by Car Use
- Total Claim Amount by Coverage Zone
- Total Claim Amount by Education
- Total Claim Amount by Kids Driving Category
- Claim Amount by Education & Marital Status

### What These Tell You
- Which age groups, vehicle makes, and geographic zones drive the majority of claims cost.
- How education and marital status correlate with claim behavior.
- The impact of child/teen drivers on overall claims.

### Growth Actions

| Finding                              | Recommended Action                                      |
|--------------------------------------|---------------------------------------------------------|
| High claims in specific age groups   | Adjust rates or introduce age-based deductibles         |
| Certain car makes dominate claims    | Review underwriting appetite or apply make-specific loading |
| Urban / Highly Urban zones costly    | Strengthen zone-based pricing                           |
| High claims with child drivers       | Launch or promote Family / Teen Driver packages         |
| Education or marital status patterns | Use as rating factors or targeted marketing segments    |

**Priority:** Focus first on segments that combine **high volume + high claim cost** — these deliver the fastest impact on loss ratio.

---

## 3. Identify Profit Leaks & Pricing Opportunities

### Queries Used
- High-Risk / Unprofitable Segments
- Geographic / Zone Risk Pricing Opportunity
- Vehicle Age Risk & Pricing Insight
- Multi-Dimensional Pricing Opportunity Matrix
- Percentile-Based Loss Ratio & Concentration Analysis

### What These Tell You
- Which combinations of zone, car use, age group, and education are unprofitable.
- How vehicle age affects claim frequency and severity.
- Whether a small percentage of policies generate a large share of total claims (classic 80/20 insight).

### Growth Actions

| Finding                                      | Recommended Action                                      |
|----------------------------------------------|---------------------------------------------------------|
| Strong Rate Increase Candidate segments      | Implement rate increases or tighter underwriting        |
| Competitive / Acquisition Opportunity        | Consider rate reductions or aggressive marketing        |
| High concentration in top claim deciles      | Focus claims management and fraud checks on top 10–20%  |
| Older vehicles show elevated risk            | Introduce vehicle-age rating factors or restrictions    |

**Key Principle:** Price for risk accurately. Do not subsidize high-risk segments with profits from low-risk ones.

---

## 4. Protect and Grow High-Value Customers

### Queries Used
- Value Tier Analysis
- Top customers by Risk-Adjusted Value Score
- Customer Lifetime Value (CLV) Ranking & Prioritization
- Advanced Risk-Adjusted Profitability by Segment
- Segment Performance

### What These Tell You
- Who your most profitable customers are (Tier 1 & Tier 2).
- How value and risk combine across different customer segments.
- Which customers deserve special retention treatment.

### Growth Actions by Value Tier

| Value Tier              | Action                                      | Suggested Approach                     |
|-------------------------|---------------------------------------------|----------------------------------------|
| Tier 1 – Top Value      | Protect & Upsell                            | Dedicated service, premium offers, multi-policy discounts |
| Tier 2 – Preferred      | Nurture & Expand                            | Loyalty rewards, higher coverage limits |
| Tier 3 – Standard       | Maintain & Monitor                          | Standard service, occasional upsell    |
| Tier 4 – Review         | Evaluate for rate action or exit            | Rate correction or non-renewal review  |

**Highest ROI:** Create a formal “Protect & Nurture” list from Tier 1 and high CLV customers and assign ownership.

---

## 5. Find Cross-Sell, Upsell & Acquisition Opportunities

### Queries Used
- Cross-sell / Upsell Candidates
- Cross-Sell Propensity Score
- Family / Multi-Driver Growth Opportunity Sizing
- Ideal Customer Profile (ICP) for Acquisition Campaigns
- Education × Marital Status Profitability Matrix

### What These Tell You
- Which existing customers are low-risk + high-income (ideal for higher limits or additional products).
- Where family / teen-driver packages have strong potential.
- The profile of your best customers (use for lookalike acquisition).

### Growth Actions

| Insight                                      | Action                                                      |
|----------------------------------------------|-------------------------------------------------------------|
| High Cross-Sell Propensity Score             | Offer higher coverage, roadside, or multi-policy discounts  |
| Families with child drivers + good risk      | Launch or push Family / Teen Driver packages                |
| Clear Ideal Customer Profile                 | Build lookalike audiences for marketing and broker incentives |
| Strong education + marital status combinations | Target these profiles in acquisition campaigns            |

**Key Principle:** It is usually cheaper and more profitable to grow existing good customers than to acquire completely new ones.

---

## 6. Reduce Churn and Retain At-Risk Customers

### Queries Used
- Customers who may leave or need intervention
- Churn Risk Scoring (At-Risk Customer Identification)

### What These Tell You
- Which customers show high claim frequency combined with lower value tiers.
- A simple risk score that prioritizes who needs immediate attention.

### Growth Actions by Risk Level

| Risk Level                          | Action                                      | Suggested Offer / Approach              |
|-------------------------------------|---------------------------------------------|-----------------------------------------|
| Critical – Immediate Intervention   | Personal outreach within 48 hours           | Retention discount + dedicated handler  |
| High Risk – Retention Offer         | Targeted retention campaign                 | Loyalty discount or coverage review     |
| Medium Risk – Monitor               | Add to watch list                           | Standard service + occasional check-in  |
| Low Risk                            | No special action                           | Continue normal servicing               |

**Highest ROI:** Focus first on customers who are both **high claim frequency** and **still relatively valuable**. These are the ones most worth saving.

---

## 7. Monitor Trends Over Time

### Queries Used
- Year-over-Year Claim Trend with Growth Rate
- Year-over-Year Cohort Performance (Vehicle Year Cohorts)
- Executive Summary – Growth Levers at a Glance

### What These Tell You
- Whether total claims cost is rising or falling over time.
- How different vehicle-year cohorts are performing.
- A quick executive view of portfolio health vs top and bottom segments.

### Growth Actions
- Investigate sudden spikes in claims cost or frequency by year.
- Watch for deteriorating cohorts early and adjust underwriting or pricing.
- Use the Executive Summary as a monthly one-page report for leadership.

---

## 8. Practical Implementation Playbook

### Step-by-Step Monthly Routine

1. **Week 1** – Run Portfolio KPIs + Dimensional Analysis. Share overview with leadership.
2. **Week 2** – Run Pricing Opportunity Matrix and High-Risk Segments. Discuss rate actions with underwriting.
3. **Week 3** – Refresh CLV Ranking, Value Tier, and Churn Risk lists. Export action lists for retention and sales teams.
4. **Week 4** – Review Cross-Sell Propensity, Family Opportunity, and Ideal Customer Profile. Plan campaigns for next month.
5. **End of Month** – Run Executive Summary and YoY Trend queries. Compare against previous month.

### Tools You Can Connect
- High-value / At-risk customer lists → CRM or customer service platform
- Ideal Customer Profile → Marketing lookalike audiences and broker targeting
- Pricing opportunity segments → Rating engine / underwriting guidelines
- Family opportunity insights → Product development and campaign briefs

---

## 9. Key Metrics to Watch Monthly

| Metric                              | Why It Matters                              | Target Direction |
|-------------------------------------|---------------------------------------------|------------------|
| Claim Frequency                     | Core indicator of risk                      | ↓                |
| Average Claim Amount                | Severity trend                              | Stable or ↓      |
| % of Policies in Tier 1 + Tier 2    | Quality of the book                         | ↑                |
| Claims per Policy (by Zone / Segment)| Pricing accuracy                            | Align with risk  |
| High Churn Risk Customers           | Retention pipeline                          | Convert / Reduce |
| Cross-Sell Propensity Pipeline      | Revenue growth opportunity                  | Convert ↑        |
| Top Decile Claim Concentration      | Dependence on a few high-cost policies      | Monitor          |

---

## 10. Summary – From Queries to Growth

| Business Goal                        | Primary Queries to Use                                      | Main Action                              |
|--------------------------------------|-------------------------------------------------------------|------------------------------------------|
| Improve loss ratio                   | Pricing Matrix, Zone Risk, High-Risk Segments, Decile Analysis | Rate action + tighter underwriting      |
| Protect profitable customers         | CLV Ranking, Value Tier, Top Risk-Adjusted Score            | Retention program for Tier 1 & 2         |
| Grow revenue from existing book      | Cross-Sell Propensity, Family Opportunity, Upsell Candidates | Targeted offers and new packages         |
| Acquire better customers             | Ideal Customer Profile                                      | Lookalike marketing & broker incentives  |
| Reduce avoidable churn               | Churn Risk Scoring, At-Risk lists                           | Early intervention on high-risk customers|
| Monitor portfolio health             | Executive Summary, YoY Trends, Segment Performance          | Monthly leadership review                |

---

## Final Recommendation

Do not try to act on every insight at once.

**Start with these three highest-impact moves:**

1. **Export and act on** the Tier 1 / high CLV customers and the highest Churn Risk customers within 7 days.
2. **Review and adjust rates** on the top “Strong Rate Increase Candidate” segments from the Pricing Opportunity Matrix.
3. **Launch or push** a Family / Teen Driver package based on the Kids Driving opportunity analysis.

These three actions alone typically deliver the fastest measurable improvement in loss ratio, retention, and revenue quality.

---

**End of Document**

*Insurance Claims & Policy Insights – SQL Queries for Business Growth*  
*Developed by Ryadul Seam*