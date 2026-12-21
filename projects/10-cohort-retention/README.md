# Customer cohort retention

What fraction of each observed first-purchase cohort buys again in subsequent calendar months?

![Analysis preview](dashboard.png)

## Dataset and provenance

- **Online Retail** — [original dataset page](https://archive.ics.uci.edu/dataset/352/online%2Bretail) · [exact downloaded file](https://archive.ics.uci.edu/static/public/352/online+retail.zip)
  - Citation: Chen, D. (2015). Online Retail. UCI. https://doi.org/10.24432/C5BW33
  - License: [source terms](https://creativecommons.org/licenses/by/4.0/)
  - File used: `Online Retail.xlsx` (downloaded 2026-12-21).

**Analysis snapshot:** [data.csv](data.csv) contains 2,650 records derived from the downloaded source. The extraction, file hashes and exact dataset references are in [source.json](source.json).

Positive noncanceled purchases with known customer IDs; every fifth sorted anonymous customer ID; aggregate purchases into observed customer-month rows. First observed month defines the cohort.

## Method

Find the first observed purchase month for each customer; build a recursive cohort-age calendar, left join activity counts, fill eligible missing activity with zero, and calculate pooled retention using eligible cohort sizes. Exclude the partial final month.

## Findings

- The systematic sample contains 861 customers observed through November 2011.
- Pooled one-month retention was 23.6%, using only cohorts with a full month of follow-up.
- At month three, pooled retention was 25.8%; this is repeat purchase in that month, not survival or cumulative retention.

## Limitations

Sample is systematic, not guaranteed representative. First observed purchase may not be first lifetime purchase. December 2011 is partial and excluded from cohort retention. Missing months are no recorded positive purchase.

## Next steps

Compare cohorts with similar follow-up lengths and examine repeat buying alongside spend. Validate conclusions on the full customer base before business use.

## Reproduce

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python projects/10-cohort-retention/analysis.py
```

The script writes result tables in [outputs/](outputs/) and recreates the preview. It runs offline using the committed source-derived snapshot.

The SQL is in [queries.sql](queries.sql). `analysis.py` imports the CSV into an in-memory SQLite table named `facts`, then runs each named query and exports the results.

To retrieve the original external files and rebuild the snapshot separately, see [the repository instructions](../../README.md#refresh-the-source-data).
