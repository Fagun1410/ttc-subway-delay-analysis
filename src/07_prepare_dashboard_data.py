# 07_prepare_dashboard_data.py
# Goal: prepare one clean row per real delay for the detailed Power BI dashboard.
# Python prepares the data. Power BI will calculate totals, counts and averages.

import pandas as pd
from pathlib import Path

# Part 1: Load the data 
project_folder = Path(__file__).resolve().parent.parent
data_file = project_folder / "data" / "ttc_subway_delays.csv"
df = pd.read_csv(data_file)

# Keep only real delays (Min Delay more than 0)
real = df[df["Min Delay"] > 0].copy()

# Part 2: Make clean date and time columns
real["Date"] = pd.to_datetime(real["Date"])
real["Month"] = real["Date"].dt.to_period("M").dt.to_timestamp()
real["Hour"] = pd.to_datetime(real["Time"], format="%H:%M").dt.hour

# Use the date to get the weekday. This corrects 23 records dated
# 26 Apr 2026 that were labelled Saturday in the raw Day column.
real["Day_Name"] = real["Date"].dt.day_name()
real["Day_Number"] = real["Date"].dt.dayofweek + 1  # Monday = 1, Sunday = 7

# Give the three subway lines readable names
line_names = {
    "YU": "Line 1 (Yonge-University)",
    "BD": "Line 2 (Bloor-Danforth)",
    "SHP": "Line 4 (Sheppard)",
}
real["Line_Clean"] = real["Line"].map(line_names).fillna("Other / not stated")

# Keep only the columns Power BI needs
dashboard = real[
    ["Date", "Month", "Hour", "Day_Name", "Day_Number",
     "Line_Clean", "Code", "Min Delay"]
].copy()

# Save and reconcile
output_file = project_folder / "output" / "dashboard_delays.csv"
dashboard.to_csv(output_file, index=False)

print("Dashboard rows:", len(dashboard))
print("Total delay minutes:", dashboard["Min Delay"].sum())
print("Median delay:", dashboard["Min Delay"].median(), "minutes")
print("Average delay:", round(dashboard["Min Delay"].mean(), 2), "minutes")
print("\nDelay minutes by line:")
print(dashboard.groupby("Line_Clean")["Min Delay"].agg(["count", "sum"]))
print("\nSaved to:", output_file)