# SQL Analytics Portfolio

3 original, reproducible case studies using synthetic data. Each project presents a business question, a documented method, tested outputs and an actionable interpretation.

**Core skills:** SQLite, CTEs, conditional aggregation, window functions, LAG, recursive CTE scaffolding, joins and cross-checks.

> AI-assisted learning portfolio. The cases use fictional businesses and data and do not represent real client engagements.

## Case studies

| Project | Example finding |
|---|---|
| [E-commerce conversion funnel](projects/03-ecommerce-funnel/) | Overall purchase conversion is 15.7%; mobile is lowest at 12.6%. View-to-cart conversion is 47.9%. |
| [Inventory replenishment risk](projects/06-inventory-risk/) | 403 of 1,000 SKUs are below the modeled reorder point; West has the highest at-risk share (42.9%). The gap at unit cost is $1.33M. |
| [Subscription cohort retention](projects/10-cohort-retention/) | 1,800 subscribers across 24 cohorts. Weighted month-three retention is 58.3% for cohorts old enough to observe it. |

### [E-commerce conversion funnel](projects/03-ecommerce-funnel/)

[![Dashboard preview](projects/03-ecommerce-funnel/dashboard.png)](projects/03-ecommerce-funnel/)

### [Inventory replenishment risk](projects/06-inventory-risk/)

[![Dashboard preview](projects/06-inventory-risk/dashboard.png)](projects/06-inventory-risk/)

### [Subscription cohort retention](projects/10-cohort-retention/)

[![Dashboard preview](projects/10-cohort-retention/dashboard.png)](projects/10-cohort-retention/)

## Reproduce the results

```bash
pip install -r requirements.txt
python run_all.py
python validate.py
```

All Python and SQL checks were run locally before publication. Supporting Python and SQL source is included to reproduce the case-study results. Data generation is seeded and limited to the projects in this repository.

## Other skill portfolios

[Power BI](https://github.com/radumrotariu/power-bi-portfolio) · [Tableau](https://github.com/radumrotariu/tableau-portfolio) · [Python](https://github.com/radumrotariu/python-analytics-portfolio)

Each project README explains assumptions, data grain, KPI calculations, limitations and the next steps needed before applying the analysis to actual operations.
