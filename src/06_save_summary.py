# 06_save_summary.py
# Save one clean summary table for Power BI:


import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_file = project_folder / "data" / "ttc_subway_delays.csv"
df = pd.read_csv(data_file)

real = df[df['Min Delay'] > 0].copy()

# ---- Step 1: Apply your fixes file (same as File 5, Part 6) ----
fixes_file = project_folder / "data" / "station_fixes.csv"
fixes = pd.read_csv(fixes_file)
name_map = dict(zip(fixes['raw_station'], fixes['clean_name']))

real['Station_Clean'] = real['Station'].map(name_map)

print("Rows with no clean name:", real['Station_Clean'].isna().sum())
# Expected: 0. If it is not 0, stop and tell Muse the number.

# ---- Step 2: Build the summary table ----
# One row per clean name. Two numbers per name:
# total minutes (sum) and number of delays (count).
summary = real.groupby('Station_Clean').agg(
    total_minutes=('Min Delay', 'sum'),
    delay_count=('Min Delay', 'count')
).reset_index()

summary = summary.sort_values('total_minutes', ascending=False)

print(summary.head(12))

# ---- Step 3: Save it where Power BI will read it ----
output_folder = project_folder / "output"
output_folder.mkdir(exist_ok=True)

summary_file = output_folder / "station_summary.csv"
summary.to_csv(summary_file, index=False)
print("Saved:", summary_file)

# ---- Step 4: Reconcile - the summary must lose nothing ----
print("Clean names in summary:", len(summary))
print("Total minutes in summary:", summary['total_minutes'].sum())
print("Total delays in summary:", summary['delay_count'].sum())

