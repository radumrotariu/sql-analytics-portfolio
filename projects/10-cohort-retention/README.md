# Subscription cohort retention

**SQL · Python** · 10,803 synthetic records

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
