# SQL analytics portfolio

SQLite, common table expressions, joins, window functions, denominator checks and cohort analysis.

## Projects

| Case study | Analysis | Original dataset |
| --- | --- | --- |
| [E-commerce session conversion](projects/03-ecommerce-conversion/) | CTEs, grouped rates, LAG and DENSE_RANK | [Online Shoppers Purchasing Intention](https://archive.ics.uci.edu/dataset/468/online%2Bshoppers%2Bpurchasing%2Bintention%2Bdataset) ([download](https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip)) |
| [Interstate traffic patterns](projects/06-traffic-operations/) | Weighted traffic profiles, CTEs and window functions | [Metro Interstate Traffic Volume](https://archive.ics.uci.edu/dataset/492/metro%2Binterstate%2Btraffic%2Bvolume) ([download](https://archive.ics.uci.edu/static/public/492/metro+interstate+traffic+volume.zip)) |
| [Customer cohort retention](projects/10-cohort-retention/) | Recursive CTEs, cohort joins and retention denominators | [Online Retail](https://archive.ics.uci.edu/dataset/352/online%2Bretail) ([download](https://archive.ics.uci.edu/static/public/352/online+retail.zip)) |

Each project includes an actual downloaded, source-derived dataset snapshot, its publisher link and direct download, a source manifest with SHA-256 checksums, analysis code, results and a chart preview. Snapshots are filtered or aggregated where appropriate; original full-size archives remain on their publishers' websites.

## Run the analyses

```bash
python -m pip install -r requirements.txt
python run_all.py
python validate.py
```

The analysis runs against committed snapshots without requiring access to the original websites. The scripts and comments explain calculations, model evaluation and assumptions.

## Refresh the source data

```bash
python prepare_data.py
```

This downloads original files from the exact URLs recorded in each project's `source.json`, checks the retrieved bytes against the original SHA-256, and writes newly constructed snapshots to `rebuilt/projects/` rather than modifying the committed data. Internet access is required. A live source (notably the World Bank indicators) may have been revised; any difference should be reviewed rather than overwritten silently.

Dataset rights belong to the cited publishers. The original source terms are linked in every project.

## Other portfolios

- [Power BI portfolio](https://github.com/radumrotariu/power-bi-portfolio)
- [Tableau portfolio](https://github.com/radumrotariu/tableau-portfolio)
- [Python analytics portfolio](https://github.com/radumrotariu/python-analytics-portfolio)
