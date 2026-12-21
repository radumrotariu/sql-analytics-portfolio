# Inventory replenishment risk

**SQL · Python** · 1,000 synthetic records

## Business question

Which SKUs and warehouses should be reviewed for potential replenishment?

![Dashboard preview](dashboard.png)

## Approach

Estimate demand over fixed lead time and safety stock (1.645 × daily demand SD × sqrt(lead days)); flag stock below reorder point, calculate gap at unit cost and ABC-value tiers using a cumulative SQL window.

## Finding

403 of 1,000 SKUs are below the modeled reorder point; West has the highest at-risk share (42.9%). The gap at unit cost is $1.33M.

## Recommended next step

Review the highest shortfall-cost SKUs and check inbound orders before proposing purchase orders.

## Reproducible deliverables

- [Input dataset](data.csv) · generated with a fixed seed by [generate_data.py](../../generate_data.py).
- [Python analysis](analysis.py) · load, validate, analyze and export chart.
- [SQL queries](queries.sql) · runnable in SQLite with the CSV loaded as `facts`.
- [Query results and model outputs](outputs/).

From the repository root:

```bash
pip install -r requirements.txt
python projects/06-inventory-risk/analysis.py
```

## Data dictionary

**Grain & time coverage:** One SKU/warehouse inventory snapshot.

| Field | Definition |
|---|---|
| `sku_id` | Unique synthetic SKU identifier |
| `warehouse` | Warehouse label |
| `category` | Product or SKU category |
| `daily_demand` | Estimated average daily demand (units/day) |
| `demand_sd` | Daily demand standard deviation (units/day) |
| `lead_days` | Fixed supplier lead time (days) |
| `on_hand` | On-hand units |
| `unit_cost` | Cost per unit (USD) |

## Limitations

Illustrative fixed lead time and independent-demand assumptions; excludes on-order stock, minimum quantities and supplier constraints. All observations are synthetic and are not real company results.

## Reproducibility

This case study was produced with AI assistance as a portfolio learning project. The Python and SQLite analyses were executed and the resulting charts are generated, not manually invented.
