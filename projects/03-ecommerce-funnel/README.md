# E-commerce conversion funnel

**SQL · Python** · 6,500 synthetic records

## Business question

Where are customers lost in the online shopping journey?

![Dashboard preview](dashboard.png)

## Approach

Enforce sequential product view, cart, checkout and purchase flags; calculate session-based and conditional step conversion; compare devices and channels using CTEs and LAG for month-over-month changes.

## Finding

Overall purchase conversion is 15.7%; mobile is lowest at 12.6%. View-to-cart conversion is 47.9%.

## Recommended next step

Prioritize usability research on mobile and experiments around product-to-cart and checkout friction; retest using randomized experiments.

## Reproducible deliverables

- [Input dataset](data.csv) · generated with a fixed seed by [generate_data.py](../../generate_data.py).
- [Python analysis](analysis.py) · load, validate, analyze and export chart.
- [SQL queries](queries.sql) · runnable in SQLite with the CSV loaded as `facts`.
- [Query results and model outputs](outputs/).

From the repository root:

```bash
pip install -r requirements.txt
python projects/03-ecommerce-funnel/analysis.py
```

## Data dictionary

**Grain & time coverage:** One browsing session; 2024.

| Field | Definition |
|---|---|
| `session_id` | Unique synthetic browsing session |
| `date` | Calendar date, ISO YYYY-MM-DD |
| `channel` | Marketing acquisition channel |
| `device` | Browsing device type |
| `product_view` | 1 if product viewed |
| `add_to_cart` | 1 if added to cart |
| `checkout` | 1 if checkout started |
| `purchase` | 1 if purchase completed |

## Limitations

One session may not equal one customer; channel differences do not establish causal uplift. All observations are synthetic and are not real company results.

## Reproducibility

This case study was produced with AI assistance as a portfolio learning project. The Python and SQLite analyses were executed and the resulting charts are generated, not manually invented.
