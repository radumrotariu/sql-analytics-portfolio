# E-commerce session conversion

Which observable session groups have higher or lower purchase conversion?

![Analysis preview](dashboard.png)

## Dataset and provenance

- **Online Shoppers Purchasing Intention** — [original dataset page](https://archive.ics.uci.edu/dataset/468/online%2Bshoppers%2Bpurchasing%2Bintention%2Bdataset) · [exact downloaded file](https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip)
  - Citation: Sakar, C. & Kastro, Y. (2018). UCI. https://doi.org/10.24432/C5F88Q
  - License: [source terms](https://creativecommons.org/licenses/by/4.0/)
  - File used: `online_shoppers_intention.csv` (downloaded 2026-12-21).

**Analysis snapshot:** [data.csv](data.csv) contains 179 records derived from the downloaded source. The extraction, file hashes and exact dataset references are in [source.json](source.json).

Group all sessions by month, visitor type, weekend flag and product-page count band; preserve session counts, purchase outcomes and bounce-rate sums for weighted aggregation.

## Method

Compute weighted conversion and bounce rates, compare visitor type and product-page groups, use LAG for monthly rate differences, and rank sufficiently large segments with DENSE_RANK.

## Findings

- 1,908 out of 12,330 sessions ended in a purchase (15.5%).
- New Visitor had the highest visitor-type conversion (24.9%).
- The 51+ product-page group had the highest conversion rate (25.3%); this is not a causal effect of page views.

## Limitations

No event sequence or revenue amount; page counts and conversion occur in the same session, so descriptive only.

## Next steps

Inspect small-group uncertainty and test interventions prospectively. The source has no ordered event-level funnel or actual purchase value.

## Reproduce

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python projects/03-ecommerce-conversion/analysis.py
```

The script writes result tables in [outputs/](outputs/) and recreates the preview. It runs offline using the committed source-derived snapshot.

The SQL is in [queries.sql](queries.sql). `analysis.py` imports the CSV into an in-memory SQLite table named `facts`, then runs each named query and exports the results.

To retrieve the original external files and rebuild the snapshot separately, see [the repository instructions](../../README.md#refresh-the-source-data).
