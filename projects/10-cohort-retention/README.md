# Subscription cohort retention

**SQL · Python** · 10,803 synthetic records

## Dataset source and provenance

- **Source:** Original AI-assisted synthetic dataset generated specifically for this portfolio. No Kaggle, company, government, or other external dataset was downloaded or used.
- **Exact dataset:** [View the original CSV used in this analysis](https://github.com/radumrotariu/sql-analytics-portfolio/blob/a004d273ace9c739818a0e38afd699ccc7d5e5cf/projects/10-cohort-retention/data.csv) (immutable GitHub commit link); [current repository CSV](data.csv).
- **Generation code:** [Exact dataset-generation block in `generate_data.py`](https://github.com/radumrotariu/sql-analytics-portfolio/blob/a004d273ace9c739818a0e38afd699ccc7d5e5cf/generate_data.py#L83-L90) (fixed NumPy random seed `42`; pandas CSV export).
- **Records:** 10,803 data rows, excluding the header.
- **Simulated coverage:** cohort_month: 2024-01 to 2025-12; activity_month: 2024-01 to 2025-12
- **How the data was generated:** Simulated 75 fictional new subscriptions per signup month; sequential monthly activity was drawn using a retention probability that varies with tenure, and monthly revenue was randomly sampled until the observation cutoff.
- **CSV SHA-256 (original published file):** `a13cf1b8ac30ac4e942795b37efb3ffb2ff1c95344c0a88d670221d937ef0a5c`.

To regenerate synthetic inputs, run `python generate_data.py` from the repository root after installing the requirements. The immutable CSV link above identifies the exact version used for published results. The dataset represents fictional records, not real-world observations.

## Business question

How rapidly do signup cohorts lose active members after acquisition?

![Dashboard preview](dashboard.png)

## Approach

Build cohort sizes and month-age counts via recursive SQL age scaffold, CTEs and left join; explicitly suppress months beyond the observation cutoff. Cross-check all eligible cells with a pandas cohort matrix.

## Finding

1,800 subscribers across 24 cohorts. Weighted month-three retention is 58.3% for cohorts old enough to observe it.

## Recommended next step

Investigate the steepest early retention declines; test onboarding changes and compare mature signup cohorts.

## Reproducible deliverables

- [Input dataset](data.csv) · generated with a fixed seed by [generate_data.py](../../generate_data.py).
- [Python analysis](analysis.py) · load, validate, analyze and export chart.
- [SQL queries](queries.sql) · runnable in SQLite with the CSV loaded as `facts`.
- [Query results and model outputs](outputs/).

From the repository root:

```bash
pip install -r requirements.txt
python projects/10-cohort-retention/analysis.py
```

## Data dictionary

**Grain & time coverage:** One active customer-month; Jan 2024–Dec 2025.

| Field | Definition |
|---|---|
| `customer_id` | Synthetic customer identifier; not personal data |
| `cohort_month` | Signup month YYYY-MM |
| `activity_month` | Observed active month YYYY-MM |
| `month_age` | Integer months since signup |
| `revenue` | Net or attributed revenue (USD) |

## Limitations

Subscription activity is generated as consecutive months; actual reactivation and billing gaps would require a distinct definition. All observations are synthetic and are not real company results.

## Reproducibility

This case study was produced with AI assistance as a portfolio learning project. The Python and SQLite analyses were executed and the resulting charts are generated, not manually invented.
