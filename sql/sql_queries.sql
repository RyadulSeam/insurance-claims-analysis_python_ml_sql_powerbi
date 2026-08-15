

-- =============================================


-- INSURANCE CLAIMS ANALYSIS  - SQL QUERIES


-- =============================================


-- Developed by Ryadul Seam


-- =============================================


-- check the data type  


-- =============================================

SELECT column_name
FROM information_schema.columns
WHERE table_name = 'insurance_policies_data' ;

select * from insurance_policies_data
limit 15 ;


-- Total Policies
SELECT COUNT(*) AS total_policies
FROM insurance_policies_data;

-- Total Claim Amount
SELECT ROUND(SUM(claim_amount)::numeric, 2) AS total_claim_amount
FROM insurance_policies_data;

-- Average Claim Amount
SELECT ROUND(AVG(claim_amount)::numeric, 2) AS avg_claim_amount
FROM insurance_policies_data;

-- Claim Frequency (overall average)
SELECT ROUND(AVG(claim_freq)::numeric, 2) AS claim_frequency
FROM insurance_policies_data;

-- Male Claims (count of policies with claims by Male)
SELECT COUNT(*) AS male_claims
FROM insurance_policies_data
WHERE gender = 'Male' AND claim_amount > 0;

-- Female Claims
SELECT COUNT(*) AS female_claims
FROM insurance_policies_data
WHERE gender = 'Female' AND claim_amount > 0;


-- Total Claim Amount by Age Group
SELECT 
    age_group,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount
FROM insurance_policies_data
GROUP BY age_group
ORDER BY 
    CASE age_group
        WHEN '15-25' THEN 1
        WHEN '26-35' THEN 2
        WHEN '36-45' THEN 3
        WHEN '46-55' THEN 4
        WHEN '56-65' THEN 5
        WHEN '66-75' THEN 6
        ELSE 7
    END;


-- Total Claim Amount by Car Make
SELECT 
    car_make,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount
FROM insurance_policies_data
GROUP BY car_make
ORDER BY SUM(claim_amount) DESC
LIMIT 10;


-- Total Claim Amount by Car Use
SELECT 
    car_use,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount,
    ROUND(
        (100.0 * SUM(claim_amount) / SUM(SUM(claim_amount)) OVER ())::numeric,
        1
    ) AS pct
FROM insurance_policies_data
GROUP BY car_use;


-- Total Claim Amount by Coverage Zone
SELECT 
    coverage_zone,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount
FROM insurance_policies_data
GROUP BY coverage_zone
ORDER BY SUM(claim_amount) DESC;


-- Total Claim Amount by Year
SELECT 
    car_year AS year,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount
FROM insurance_policies_data
WHERE car_year BETWEEN 1980 AND 2020
GROUP BY car_year
ORDER BY car_year;


-- Total Claim Amount by Kids Driving Category
SELECT 
    CASE 
        WHEN kids_driving = 0 THEN 'No Child Drivers'
        WHEN kids_driving = 1 THEN '1 Child Driver'
        WHEN kids_driving = 2 THEN '2 Child Drivers'
        WHEN kids_driving >= 3 THEN '3+ Child Drivers'
        ELSE 'Unknown'
    END AS kids_driving_category,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount
FROM insurance_policies_data
GROUP BY 
    CASE 
        WHEN kids_driving = 0 THEN 'No Child Drivers'
        WHEN kids_driving = 1 THEN '1 Child Driver'
        WHEN kids_driving = 2 THEN '2 Child Drivers'
        WHEN kids_driving >= 3 THEN '3+ Child Drivers'
        ELSE 'Unknown'
    END
ORDER BY kids_driving_category;


-- Total Claim Amount by Education
SELECT 
    education,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total_claim_amount_m,
    ROUND(
        (100.0 * SUM(claim_amount) / SUM(SUM(claim_amount)) OVER ())::numeric,
        2
    ) AS pct
FROM insurance_policies_data
GROUP BY education
ORDER BY SUM(claim_amount) DESC;


-- Claim Amount by Education & Marital Status
SELECT 
    education,
    ROUND(SUM(claim_amount) FILTER (WHERE marital_status = 'Divorced')::numeric / 1000000, 1) AS divorced,
    ROUND(SUM(claim_amount) FILTER (WHERE marital_status = 'Married')::numeric / 1000000, 1) AS married,
    ROUND(SUM(claim_amount) FILTER (WHERE marital_status = 'Separated')::numeric / 1000000, 1) AS separated,
    ROUND(SUM(claim_amount) FILTER (WHERE marital_status = 'Single')::numeric / 1000000, 1) AS single,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS total
FROM insurance_policies_data
GROUP BY education
ORDER BY education;


-- Detail / Drill-through
SELECT 
    id,
    age,
    car_color,
    car_model AS model,
    car_make AS make,
    car_use AS use,
    car_year AS year,
    claim_amount,
    claim_freq AS claim_frequency,
    coverage_zone,
    education,
    gender,
    household_income,
    CASE 
        WHEN kids_driving = 0 THEN 'No Child Drivers'
        WHEN kids_driving = 1 THEN '1 Child Driver'
        WHEN kids_driving = 2 THEN '2 Child Drivers'
        ELSE '3+ Child Drivers'
    END AS kids_driving_category,
    marital_status
FROM insurance_policies_data
ORDER BY id
LIMIT 100;   


-- Top 10 highest claim frequency + amount combinations
SELECT 
    car_make,
    car_use,
    coverage_zone,
    age_group,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_claim_freq,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS total_claims_m,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim
FROM insurance_policies_data
GROUP BY car_make, car_use, coverage_zone, age_group
HAVING COUNT(*) > 50
ORDER BY total_claims_m DESC
LIMIT 15;


-- Value Tier Analysis
SELECT 
    value_tier,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS total_claims_m,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income
FROM insurance_policies_data
GROUP BY value_tier
ORDER BY value_tier;


-- Approximate loss ratio using claim_amount vs household_income or a premium proxy
SELECT 
    segment_label,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m,
    ROUND((AVG(claim_income_ratio) * 100)::numeric, 2) AS avg_claim_to_income_pct,
    ROUND(AVG(lifetime_claims_burden)::numeric, 0) AS avg_lifetime_burden
FROM insurance_policies_data
GROUP BY segment_label
ORDER BY claims_m DESC;


-- Teen / Young Driver Exposure Opportunity
SELECT 
    CASE WHEN kids_driving > 0 THEN 'Has Child Drivers' ELSE 'No Child Drivers' END AS has_kids,
    age_group,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m,
    ROUND(AVG(claim_freq), 2) AS avg_freq
FROM insurance_policies_data
GROUP BY 1, 2
ORDER BY 1, 2;


-- Geographic / Zone Risk Pricing Opportunity
SELECT 
    coverage_zone,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_claim_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim_amount,
    ROUND((SUM(claim_amount)::numeric / COUNT(*))::numeric, 0) AS claims_per_policy
FROM insurance_policies_data
GROUP BY coverage_zone
ORDER BY claims_per_policy DESC;



-- Cross-sell / Upsell Candidates (Low claim frequency + high income)

SELECT 
    id,
    age,
    gender,
    education,
    marital_status,
    household_income,
    claim_freq,
    claim_amount,
    value_tier,
    segment_label
FROM insurance_policies_data
WHERE claim_freq = 0 
  AND household_income > 150000
  AND value_tier IN ('Tier 1 - Top Value', 'Tier 2 - Preferred')
ORDER BY household_income DESC
LIMIT 50;


-- Year-over-Year Claim Trend with Growth Rate
WITH yearly AS (
    SELECT 
        car_year AS year,
        SUM(claim_amount) AS total_claims
    FROM insurance_policies_data
    WHERE car_year BETWEEN 1995 AND 2020
    GROUP BY car_year
)
SELECT 
    year,
    ROUND((total_claims / 1000000.0)::numeric, 2) AS claims_m,
    ROUND(
        (100.0 * (total_claims - LAG(total_claims) OVER (ORDER BY year)) 
         / NULLIF(LAG(total_claims) OVER (ORDER BY year), 0))::numeric,
        1
    ) AS yoy_growth_pct
FROM yearly
ORDER BY year;


-- Education × Gender × Marital Status Deep Dive
SELECT 
    education,
    gender,
    marital_status,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m,
    ROUND(AVG(claim_freq), 2) AS avg_freq
FROM insurance_policies_data
GROUP BY 1,2,3
ORDER BY claims_m DESC;



-- Recommended Indexes for Performance
CREATE INDEX idx_ipd_age_group ON insurance_policies_data (age_group);
CREATE INDEX idx_ipd_car_make ON insurance_policies_data (car_make);
CREATE INDEX idx_ipd_car_use ON insurance_policies_data (car_use);
CREATE INDEX idx_ipd_coverage_zone ON insurance_policies_data (coverage_zone);
CREATE INDEX idx_ipd_education ON insurance_policies_data (education);
CREATE INDEX idx_ipd_gender ON insurance_policies_data (gender);
CREATE INDEX idx_ipd_marital ON insurance_policies_data (marital_status);
CREATE INDEX idx_ipd_car_year ON insurance_policies_data (car_year);
CREATE INDEX idx_ipd_claim_amount ON insurance_policies_data (claim_amount);



-- Top customers by Risk-Adjusted Value Score (best for retention & upselling)
SELECT 
    id,
    age,
    gender,
    education,
    marital_status,
    household_income,
    car_make,
    car_use,
    coverage_zone,
    claim_freq,
    claim_amount,
    value_tier,
    risk_adjusted_value_score,
    lifetime_claims_burden,
    segment_label
FROM insurance_policies_data
WHERE value_tier IN ('Tier 1 - Top Value', 'Tier 2 - Preferred')
ORDER BY risk_adjusted_value_score DESC
LIMIT 100;



-- High-Risk / Unprofitable Segments (Tighten Underwriting or Raise Premiums)
SELECT 
    coverage_zone,
    car_use,
    age_group,
    education,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_claim_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS total_claims_m,
    ROUND((AVG(claim_income_ratio) * 100)::numeric, 2) AS avg_claim_to_income_pct
FROM insurance_policies_data
GROUP BY coverage_zone, car_use, age_group, education
HAVING COUNT(*) >= 30
ORDER BY total_claims_m DESC
LIMIT 20;



-- Ideal for offering higher coverage, roadside, or family policies
SELECT 
    id,
    age_group,
    gender,
    education,
    marital_status,
    household_income,
    kids_driving,
    claim_freq,
    claim_amount,
    value_tier,
    segment_label
FROM insurance_policies_data
WHERE claim_freq <= 1
  AND household_income >= 120000
  AND value_tier IN ('Tier 1 - Top Value', 'Tier 2 - Preferred', 'Tier 3 - Standard')
ORDER BY household_income DESC, claim_freq ASC
LIMIT 200;



-- Strong candidate for "Family + Teen Driver" package or higher deductibles
SELECT 
    CASE 
        WHEN kids_driving = 0 THEN 'No Child Drivers'
        WHEN kids_driving = 1 THEN '1 Child Driver'
        WHEN kids_driving = 2 THEN '2 Child Drivers'
        ELSE '3+ Child Drivers'
    END AS kids_category,
    age_group,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income
FROM insurance_policies_data
GROUP BY kids_category, age_group
ORDER BY kids_category, age_group;



-- Geographic Pricing Opportunity (Zone Risk)
SELECT 
    coverage_zone,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_claim_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim_amount,
    ROUND((SUM(claim_amount)::numeric / COUNT(*))::numeric, 0) AS claims_per_policy,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income
FROM insurance_policies_data
GROUP BY coverage_zone
ORDER BY claims_per_policy DESC;



-- Education × Marital Status Profitability Matrix
SELECT 
    education,
    marital_status,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score
FROM insurance_policies_data
GROUP BY education, marital_status
ORDER BY claims_m DESC;


-- Vehicle Age Risk & Pricing Insight
SELECT 
    CASE 
        WHEN vehicle_age <= 3 THEN '0-3 years'
        WHEN vehicle_age BETWEEN 4 AND 7 THEN '4-7 years'
        WHEN vehicle_age BETWEEN 8 AND 12 THEN '8-12 years'
        ELSE '13+ years'
    END AS vehicle_age_band,
    car_use,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m
FROM insurance_policies_data
GROUP BY vehicle_age_band, car_use
ORDER BY vehicle_age_band, car_use;



-- Customers who may leave or need intervention
SELECT 
    id,
    age,
    gender,
    education,
    marital_status,
    household_income,
    claim_freq,
    claim_amount,
    lifetime_claims_burden,
    value_tier,
    segment_label,
    risk_category
FROM insurance_policies_data
WHERE claim_freq >= 2
  AND value_tier IN ('Tier 3 - Standard', 'Tier 4 - Review')
ORDER BY lifetime_claims_burden DESC
LIMIT 100;



-- Profile of the most profitable customers (use for marketing lookalikes)
SELECT 
    age_group,
    gender,
    education,
    marital_status,
    car_use,
    coverage_zone,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income
FROM insurance_policies_data
WHERE value_tier IN ('Tier 1 - Top Value', 'Tier 2 - Preferred')
GROUP BY age_group, gender, education, marital_status, car_use, coverage_zone
HAVING COUNT(*) >= 20
ORDER BY avg_value_score DESC
LIMIT 15;



-- Claim Frequency vs Income Ratio (Pricing Fairness Check)
SELECT 
    income_bin,
    risk_category,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim,
    ROUND((AVG(claim_income_ratio) * 100)::numeric, 2) AS avg_claim_income_pct
FROM insurance_policies_data
GROUP BY income_bin, risk_category
ORDER BY income_bin, risk_category;


-- Segment Performance 
SELECT 
    segment_label,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS total_claims_m,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(lifetime_claims_burden)::numeric, 0) AS avg_lifetime_burden,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income,
    COUNT(*) FILTER (WHERE claim_freq = 0) AS zero_claim_policies
FROM insurance_policies_data
GROUP BY segment_label
ORDER BY avg_value_score DESC;


-- Year-over-Year Claim Trend with Growth & Concentration
WITH yearly AS (
    SELECT 
        car_year AS year,
        COUNT(*) AS policies,
        SUM(claim_amount) AS total_claims,
        AVG(claim_freq) AS avg_freq
    FROM insurance_policies_data
    WHERE car_year BETWEEN 2000 AND 2020
    GROUP BY car_year
)
SELECT 
    year,
    policies,
    ROUND((total_claims / 1000000.0)::numeric, 2) AS claims_m,
    ROUND(avg_freq::numeric, 2) AS avg_freq,
    ROUND(
        (100.0 * (total_claims - LAG(total_claims) OVER (ORDER BY year)) 
         / NULLIF(LAG(total_claims) OVER (ORDER BY year), 0))::numeric,
        1
    ) AS yoy_claims_growth_pct
FROM yearly
ORDER BY year;


-- Customer Lifetime Value (CLV) Ranking & Prioritization
WITH clv AS (
    SELECT 
        id,
        age,
        gender,
        education,
        marital_status,
        household_income,
        claim_freq,
        claim_amount,
        lifetime_claims_burden,
        risk_adjusted_value_score,
        value_tier,
        segment_label,
        -- Approximate CLV proxy
        (risk_adjusted_value_score - lifetime_claims_burden) AS clv_proxy,
        PERCENT_RANK() OVER (ORDER BY risk_adjusted_value_score DESC) AS value_percentile,
        PERCENT_RANK() OVER (ORDER BY lifetime_claims_burden ASC) AS low_claim_percentile
    FROM insurance_policies_data
)
SELECT 
    id,
    age,
    gender,
    education,
    household_income,
    value_tier,
    segment_label,
    ROUND(clv_proxy::numeric, 0) AS clv_proxy,
    ROUND((value_percentile * 100)::numeric, 1) AS value_pctile,
    ROUND((low_claim_percentile * 100)::numeric, 1) AS low_claim_pctile,
    CASE 
        WHEN value_percentile >= 0.80 AND low_claim_percentile >= 0.70 THEN 'Elite - Protect & Upsell'
        WHEN value_percentile >= 0.60 THEN 'High Value - Nurture'
        WHEN value_percentile <= 0.20 AND low_claim_percentile <= 0.30 THEN 'High Risk - Review/Exit'
        ELSE 'Standard'
    END AS growth_action
FROM clv
ORDER BY clv_proxy DESC
LIMIT 150;



-- Advanced Risk-Adjusted Profitability by Segment
SELECT 
    segment_label,
    value_tier,
    COUNT(*) AS policies,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(claim_amount)::numeric, 0) AS avg_claim,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS total_claims_m,
    ROUND(AVG(lifetime_claims_burden)::numeric, 0) AS avg_lifetime_burden,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score,
    ROUND(AVG((risk_adjusted_value_score - lifetime_claims_burden))::numeric, 0) AS avg_net_value,
    ROUND((100.0 * COUNT(*) FILTER (WHERE claim_freq = 0) / COUNT(*))::numeric, 1) AS zero_claim_pct
FROM insurance_policies_data
GROUP BY segment_label, value_tier
ORDER BY avg_net_value DESC;



-- Multi-Dimensional Pricing Opportunity Matrix
WITH base AS (
    SELECT 
        coverage_zone,
        car_use,
        age_group,
        education,
        COUNT(*) AS policies,
        AVG(claim_freq) AS avg_freq,
        AVG(claim_amount) AS avg_claim,
        SUM(claim_amount) AS total_claims,
        AVG(household_income) AS avg_income
    FROM insurance_policies_data
    GROUP BY coverage_zone, car_use, age_group, education
    HAVING COUNT(*) >= 25
)
SELECT 
    coverage_zone,
    car_use,
    age_group,
    education,
    policies,
    ROUND(avg_freq::numeric, 2) AS avg_freq,
    ROUND(avg_claim::numeric, 0) AS avg_claim,
    ROUND((total_claims / 1000000.0)::numeric, 2) AS claims_m,
    ROUND(avg_income::numeric, 0) AS avg_income,
    ROUND((total_claims / policies)::numeric, 0) AS claims_per_policy,
    -- Pricing pressure indicator
    CASE 
        WHEN avg_freq > 1.2 AND avg_claim > 6000 THEN 'Strong Rate Increase Candidate'
        WHEN avg_freq > 0.8 AND avg_claim > 4500 THEN 'Moderate Rate Review'
        WHEN avg_freq < 0.3 AND avg_claim < 2500 THEN 'Competitive / Acquisition Opportunity'
        ELSE 'Monitor'
    END AS pricing_action
FROM base
ORDER BY claims_per_policy DESC;



-- Churn Risk Scoring (At-Risk Customer Identification)
WITH scored AS (
    SELECT 
        id,
        age,
        gender,
        education,
        marital_status,
        household_income,
        claim_freq,
        claim_amount,
        lifetime_claims_burden,
        value_tier,
        segment_label,
        -- Simple risk score (higher = more at risk)
        (claim_freq * 25) + 
        (CASE WHEN claim_amount > 8000 THEN 30 ELSE 0 END) +
        (CASE WHEN value_tier = 'Tier 4 - Review' THEN 25 ELSE 0 END) +
        (CASE WHEN lifetime_claims_burden > 15000 THEN 20 ELSE 0 END) AS churn_risk_score
    FROM insurance_policies_data
)
SELECT 
    id,
    age,
    gender,
    education,
    household_income,
    claim_freq,
    claim_amount,
    value_tier,
    segment_label,
    churn_risk_score,
    CASE 
        WHEN churn_risk_score >= 70 THEN 'Critical - Immediate Intervention'
        WHEN churn_risk_score >= 45 THEN 'High Risk - Retention Offer'
        WHEN churn_risk_score >= 25 THEN 'Medium Risk - Monitor'
        ELSE 'Low Risk'
    END AS risk_level
FROM scored
WHERE churn_risk_score >= 25
ORDER BY churn_risk_score DESC
LIMIT 200;



-- Ideal Customer Profile (ICP) for Acquisition Campaigns
WITH top_performers AS (
    SELECT *
    FROM insurance_policies_data
    WHERE value_tier IN ('Tier 1 - Top Value', 'Tier 2 - Preferred')
      AND claim_freq <= 1
)
SELECT 
    age_group,
    gender,
    education,
    marital_status,
    car_use,
    coverage_zone,
    COUNT(*) AS policies,
    ROUND(AVG(household_income)::numeric, 0) AS avg_income,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score,
    ROUND((100.0 * COUNT(*) / SUM(COUNT(*)) OVER ())::numeric, 2) AS pct_of_top_performers
FROM top_performers
GROUP BY age_group, gender, education, marital_status, car_use, coverage_zone
HAVING COUNT(*) >= 15
ORDER BY avg_value_score DESC, policies DESC
LIMIT 20;


-- Family / Multi-Driver Growth Opportunity Sizing
WITH grouped AS (
    SELECT 
        CASE 
            WHEN kids_driving = 0 THEN 'No Child Drivers'
            WHEN kids_driving = 1 THEN '1 Child Driver'
            WHEN kids_driving = 2 THEN '2 Child Drivers'
            ELSE '3+ Child Drivers'
        END AS kids_category,
        age_group,
        COUNT(*) AS policies,
        AVG(claim_freq) AS avg_freq,
        SUM(claim_amount) AS total_claims,
        AVG(household_income) AS avg_income,
        AVG(risk_adjusted_value_score) AS avg_value_score,
        MAX(kids_driving) AS max_kids
    FROM insurance_policies_data
    GROUP BY kids_category, age_group
)
SELECT 
    kids_category,
    age_group,
    policies,
    ROUND(avg_freq::numeric, 2) AS avg_freq,
    ROUND(total_claims::numeric / 1000000, 2) AS claims_m,
    ROUND(avg_income::numeric, 0) AS avg_income,
    ROUND(avg_value_score::numeric, 0) AS avg_value_score,
    CASE 
        WHEN max_kids >= 1 AND avg_freq < 0.8 AND avg_income > 100000 
            THEN 'High Potential - Family Package'
        WHEN max_kids >= 2 AND avg_freq > 1.2 
            THEN 'Risk - Higher Deductible / Restriction'
        ELSE 'Standard'
    END AS opportunity
FROM grouped
ORDER BY kids_category, age_group;



-- Percentile-Based Loss Ratio & Concentration Analysis
WITH ranked AS (
    SELECT 
        id,
        claim_amount,
        claim_freq,
        NTILE(10) OVER (ORDER BY claim_amount DESC) AS claim_decile,
        SUM(claim_amount) OVER () AS total_claims
    FROM insurance_policies_data
    WHERE claim_amount > 0
)
SELECT 
    claim_decile,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 2) AS claims_m,
    ROUND((100.0 * SUM(claim_amount) / MAX(total_claims))::numeric, 1) AS pct_of_total_claims,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq
FROM ranked
GROUP BY claim_decile
ORDER BY claim_decile;



-- Year-over-Year Cohort Performance (Vehicle Year Cohorts)
WITH yearly AS (
    SELECT 
        car_year,
        COUNT(*) AS policies,
        SUM(claim_amount) AS total_claims,
        AVG(claim_freq) AS avg_freq,
        AVG(risk_adjusted_value_score) AS avg_value
    FROM insurance_policies_data
    WHERE car_year BETWEEN 2005 AND 2020
    GROUP BY car_year
)
SELECT 
    car_year,
    policies,
    ROUND((total_claims / 1000000.0)::numeric, 2) AS claims_m,
    ROUND(avg_freq::numeric, 2) AS avg_freq,
    ROUND(avg_value::numeric, 0) AS avg_value_score,
    ROUND(
        (100.0 * (total_claims - LAG(total_claims) OVER (ORDER BY car_year)) 
         / NULLIF(LAG(total_claims) OVER (ORDER BY car_year), 0))::numeric,
        1
    ) AS yoy_claims_growth_pct,
    ROUND((avg_freq - LAG(avg_freq) OVER (ORDER BY car_year))::numeric, 2) AS yoy_freq_change
FROM yearly
ORDER BY car_year;



-- Cross-Sell Propensity Score (Low Risk + High Income + Specific Profiles)
SELECT 
    id,
    age_group,
    gender,
    education,
    marital_status,
    household_income,
    kids_driving,
    claim_freq,
    value_tier,
    -- Simple propensity score
    (CASE WHEN claim_freq = 0 THEN 40 ELSE 0 END) +
    (CASE WHEN household_income >= 150000 THEN 30 ELSE 
          CASE WHEN household_income >= 100000 THEN 15 ELSE 0 END END) +
    (CASE WHEN education IN ('Masters', 'PhD') THEN 15 ELSE 0 END) +
    (CASE WHEN kids_driving >= 1 THEN 10 ELSE 0 END) +
    (CASE WHEN value_tier IN ('Tier 1 - Top Value', 'Tier 2 - Preferred') THEN 20 ELSE 0 END)
    AS cross_sell_score
FROM insurance_policies_data
WHERE claim_freq <= 1
ORDER BY cross_sell_score DESC
LIMIT 300;


-- Executive Summary – Growth Levers at a Glance
SELECT 
    'Total Portfolio' AS metric,
    COUNT(*) AS policies,
    ROUND(SUM(claim_amount)::numeric / 1000000, 1) AS claims_m,
    ROUND(AVG(claim_freq)::numeric, 2) AS avg_freq,
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0) AS avg_value_score
FROM insurance_policies_data

UNION ALL

SELECT 
    'Top 20% Value Customers',
    COUNT(*),
    ROUND(SUM(claim_amount)::numeric / 1000000, 1),
    ROUND(AVG(claim_freq)::numeric, 2),
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0)
FROM (
    SELECT *, PERCENT_RANK() OVER (ORDER BY risk_adjusted_value_score DESC) AS pr
    FROM insurance_policies_data
) t
WHERE pr <= 0.20

UNION ALL

SELECT 
    'Bottom 20% Value + High Claims',
    COUNT(*),
    ROUND(SUM(claim_amount)::numeric / 1000000, 1),
    ROUND(AVG(claim_freq)::numeric, 2),
    ROUND(AVG(risk_adjusted_value_score)::numeric, 0)
FROM (
    SELECT *, 
           PERCENT_RANK() OVER (ORDER BY risk_adjusted_value_score) AS low_value_pr,
           PERCENT_RANK() OVER (ORDER BY claim_amount DESC) AS high_claim_pr
    FROM insurance_policies_data
) t
WHERE low_value_pr <= 0.20 AND high_claim_pr <= 0.30;
