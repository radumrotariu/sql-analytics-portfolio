# E-commerce conversion funnel

**SQL · Python** · 6,500 synthetic records

## Dataset source and provenance

- **Source:** Original AI-assisted synthetic dataset generated specifically for this portfolio. No Kaggle, company, government, or other external dataset was downloaded or used.
- **Exact dataset:** [View the original CSV used in this analysis](https://github.com/radumrotariu/sql-analytics-portfolio/blob/a004d273ace9c739818a0e38afd699ccc7d5e5cf/projects/03-ecommerce-funnel/data.csv) (immutable GitHub commit link); [current repository CSV](data.csv).
- **Generation code:** [Exact dataset-generation block in `generate_data.py`](https://github.com/radumrotariu/sql-analytics-portfolio/blob/a004d273ace9c739818a0e38afd699ccc7d5e5cf/generate_data.py#L33-L37) (fixed NumPy random seed `42`; pandas CSV export).
- **Records:** 6,500 data rows, excluding the header.
- **Simulated coverage:** date: 2024-01-01 to 2024-12-30
- **How the data was generated:** Simulated website sessions and acquisition channels/devices, then sampled sequential conditional product-view, cart, checkout and purchase events. Each successive stage requires the previous stage.
- **CSV SHA-256 (original published file):** `36525aa0e22dcf814df999297a101fd0e57b0e392b8e6c04300439bc73dc3b65`.

To regenerate synthetic inputs, run `python generate_data.py` from the repository root after installing the requirements. The immutable CSV link above identifies the exact version used for published results. The dataset represents fictional records, not real-world observations.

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
