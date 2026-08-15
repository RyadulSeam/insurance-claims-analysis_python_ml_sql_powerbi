# Executive Summary — Insurance Claims & Policy Insights Dashboard

**Prepared by **Ryadul Seam** — Data Analytics & Power BI Consultant, Founder of Seam Analytics**

---

## Overview

This dashboard gives underwriting, pricing, and marketing teams a single, real-time view of the claims and policy book — **37,541 policies** and **$187.8M in total claim exposure** — without needing to touch a spreadsheet or wait on a report request.

Every screen shares one design language: navy-and-teal styling pulled directly from the client's brand logo, built first in Figma and then implemented pixel-for-pixel in Power BI, with custom DAX-driven KPIs and tooltips throughout. A single **"Select Measure"** control — Total Claim Amount, Total Policies, or the other tracked metrics — drives every chart and chart title on the page simultaneously, so the same two-page report answers multiple business questions without needing a separate page per metric.

---

## At a Glance

| Metric | Value |
|---|---|
| Total Policies | 37,541 |
| Total Claim Amount | $187.8M |
| Average Claim Amount | $5,003 |
| Claim Frequency (avg.) | 0.51 |
| Male Claims | 18.7K |
| Female Claims | 18.8K |

---

## How the Dashboard Works

**Overview Page** — the executive landing view. Six headline KPIs sit above six dynamic charts (by age group, car make, car use, coverage zone, year, kids-driving category, education) plus a cross-tab of claim amount by education and marital status. Every one of these charts and its title updates instantly when the "Select Measure" toggle changes — the same layout serves as a Total Claim Amount view or a Total Policies view without duplicating a single page.

**Drill-Through** — clicking any bar (e.g., a specific age group) opens a custom tooltip with the exact figure, then a **Drill-Through** action jumps straight into a filtered Details page for that segment — turning a summary chart into an investigation tool with one click.

**Details Page** — the full policy-level grain: every policyholder record with ID, demographics, vehicle, coverage zone, and claim history, filterable by the same left-hand panel (car model, color, gender, marital status) used across every page for a consistent navigation experience.

---

## Key Insights

- **Commercial-use vehicles drive 80.1% of total claim dollars** ($150.4M) against only 19.9% ($37.4M) for private use — despite roughly even policy counts across use types, commercial risk exposure is dramatically higher.
- **Claim volume is broadly flat by coverage zone** — Urban, Highly Urban, Rural, Suburban, and Highly Rural all sit within a tight $37.3M–$38.2M band, meaning geography alone isn't a strong risk differentiator in this book.
- **Ford and Chevrolet account for $31.4M combined** — more than a third of the top-10 car-make claim total — largely a function of fleet size and popularity rather than per-vehicle risk.
- **Bachelor's degree holders represent half the claim book** ($94.02M, 50.06%), with High School close behind at $51.8M (27.58%) — a useful lens for tailoring communication and product messaging by education segment.
- **Claims with no child drivers dominate the portfolio** ($134M), dropping off sharply as the kids-driving count rises — consistent with a book where most policies aren't carrying the added risk of teen drivers.
- **A clear structural shift appears around 1990–2000** in the claims-by-year trend, with volume roughly 5x higher post-2000 than pre-1990 — reflecting portfolio growth over time rather than a risk event.

---

## From Insight to Action: Underwriting Segments

Beyond the dashboard's descriptive view, the underlying analysis grouped policyholders into four actionable segments based on their actual claim behavior:

| Segment | Share of Book | Recommended Action |
|---|---|---|
| High-Frequency Repeat Claimants | 11.0% | Priority underwriting review — this group files claims roughly 15x more often than the rest of the book |
| Family / Teen-Driver Exposure | 10.1% | Natural fit for a teen-driver rider product |
| Low-Risk / Low-Severity | 40.2% | Best segment for retention and loyalty offers |
| Low-Frequency, High-Severity | 38.7% | Rare but costly — factor into reserve planning |

These segments are available as a lookup table so they can be layered onto the dashboard as an additional filter or slicer if the client wants to track segment mix over time.

---

## Recommendation

Use this dashboard as the standing view for portfolio health and the segment table above for targeted underwriting and marketing action — the two are designed to work together: the dashboard shows *what's happening*, the segments show *who to act on*.

---

## About Seam Analytics

Seam Analytics designs and builds end-to-end BI solutions — from raw data through modeling to a polished, brand-matched dashboard — for teams that need decisions made faster than a manual report cycle allows.

**Ryadul Seam** — Data Analytics & Power BI Consultant, Founder of Seam Analytics

📧 ryadulisla@gmail.com · 

🔗 [linkedin.com/in/ryadulseam-data](https://linkedin.com/in/ryadulseam-data) · 

💻 [github.com/RyadulSeam](https://github.com/RyadulSeam)