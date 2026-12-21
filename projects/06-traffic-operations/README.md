# Interstate traffic patterns

When is westbound I-94 traffic typically highest, and how does the weekday hourly profile differ from weekends?

![Analysis preview](dashboard.png)

## Dataset and provenance

- **Metro Interstate Traffic Volume** — [original dataset page](https://archive.ics.uci.edu/dataset/492/metro%2Binterstate%2Btraffic%2Bvolume) · [exact downloaded file](https://archive.ics.uci.edu/static/public/492/metro+interstate+traffic+volume.zip)
  - Citation: Hogue, J. (2019). Metro Interstate Traffic Volume. UCI. https://doi.org/10.24432/C5X60B
  - License: [source terms](https://creativecommons.org/licenses/by/4.0/)
  - File used: `Metro_Interstate_Traffic_Volume.csv.gz` (downloaded 2026-12-21).

**Analysis snapshot:** [data.csv](data.csv) contains 1,512 records derived from the downloaded source. The extraction, file hashes and exact dataset references are in [source.json](source.json).

Average traffic volume for duplicate weather-linked timestamps; restrict to 2018; aggregate by month, weekday and hour, retaining observed-hour counts and vehicle sums.

## Method

Average duplicate timestamps before aggregating, compare weekday and weekend hourly volumes, use ROW_NUMBER to identify the peak hour for each day, and track monthly change with LAG.

## Findings

- The 2018 snapshot covers 6,533 observed hours and averages 3,324 vehicles per observed hour.
- The weekday hourly profile peaks at 16:00 (6,358 vehicles/hour).
- The weekend profile peaks at 12:00 (4,475 vehicles/hour). Missing timestamps are excluded, not interpreted as zero.

## Limitations

2018 records end in September; missing hours are not zero; one measurement station, not the whole highway network.

## Next steps

Validate coverage by month and assess traffic disruption or seasonal patterns before applying the profile to transportation planning.

## Reproduce

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python projects/06-traffic-operations/analysis.py
```

The script writes result tables in [outputs/](outputs/) and recreates the preview. It runs offline using the committed source-derived snapshot.

The SQL is in [queries.sql](queries.sql). `analysis.py` imports the CSV into an in-memory SQLite table named `facts`, then runs each named query and exports the results.

To retrieve the original external files and rebuild the snapshot separately, see [the repository instructions](../../README.md#refresh-the-source-data).
