# TTC Subway Delay Analysis

Analysis of Toronto subway delay records from Toronto Open Data
(Jan 2025 – Oct 2026), built with Python (pandas) for data cleaning and
Power BI for dashboard reporting.

## Key results

- 50,682 records analysed; 17,296 real delays totalling 131,842 minutes
- Median delay 5 minutes; average 7.62 minutes (extreme delays pull the
  average up, so both are reported)
- Bloor-Yonge has the highest delay minutes (5,815; 940 delays),
  followed by Kipling (4,898) and Kennedy (4,371)
- Delays occur most often at rush hour: 8 a.m. (1,123) and 5 p.m. (1,125)
- January 2026 spike (12,376 minutes) is an extreme-event effect:
  8 records on 25–26 Jan contribute 4,749 minutes

## Why cleaning mattered

Raw station names were inconsistent: 488 spellings standardized to
83 clean names against a reference station list (longest match first,
segment records kept separate, auditable fixes file). Cleaning changed
the headline result — raw data split Bloor-Yonge into two names
(BLOOR STATION / YONGE BD STATION), hiding the true top station.
Weekday was derived from the date after finding 23 mislabelled records.
Totals were reconciled before and after cleaning.

## Workflow

Python prepares the data; Power BI calculates and visualizes.

| Step | File | Purpose |
|---|---|---|
| 1 | `src/01_load_data.py` | Load raw CSV, inspect shape and columns |
| 2 | `src/02_explore_delays.py` | Explore delay distribution |
| 3 | `src/03_filter_real_delays.py` | Keep real delays (Min Delay > 0) |
| 4 | `src/04_...` | Station-name exploration |
| 5 | `src/05_clean_stations.py` | Standardize station names, auditable fixes |
| 6 | `src/06_save_summary.py` | Save station summary for Power BI |
| 7 | `src/07_prepare_dashboard_data.py` | One clean row per delay for dashboard |

Outputs: `output/station_summary.csv`, `output/dashboard_delays.csv`.
Dashboard: `PowerBI Dashboard/ttc_subway_delay_dashboard.pbix`
(Overview: KPI cards + top-10 stations; When: month trend + hour chart).

Insights and recommended actions: `insights_and_recommendations.txt`.

## Data source

City of Toronto Open Data — TTC Subway Delay Data.
