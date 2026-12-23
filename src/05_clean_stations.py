# 05_clean_stations.py
# Goal: give every spelling of the same station one name.
# Method: match each spelling against the real station list (keyword matching).

import pandas as pd
from pathlib import Path

# ---------- Part 1: Load the data ----------
project_folder = Path(__file__).resolve().parent.parent
data_file = project_folder / "data" / "ttc_subway_delays.csv"
df = pd.read_csv(data_file)

# Keep only real delays (Min Delay more than 0)
real = df[df['Min Delay'] > 0].copy()

print("Different station spellings:", real['Station'].nunique())

# Exploration: how many Kipling spellings are there?
kipling_rows = real[real['Station'].str.contains('KIPLING', na=False)]
print(kipling_rows['Station'].value_counts())

# ---------- Part 2: List every spelling ----------
spellings = real['Station'].value_counts().reset_index()
spellings.columns = ['raw_station', 'events']

# ---------- Part 3: The real station list + aliases ----------
stations = [
    'VAUGHAN METROPOLITAN CENTRE', 'HIGHWAY 407', 'PIONEER VILLAGE',
    'YORK UNIVERSITY', 'FINCH WEST', 'DOWNSVIEW PARK', 'SHEPPARD WEST',
    'WILSON', 'YORKDALE', 'LAWRENCE WEST', 'GLENCAIRN', 'EGLINTON WEST',
    'ST CLAIR WEST', 'DUPONT', 'SPADINA', 'ST GEORGE', 'MUSEUM',
    'QUEENS PARK', 'ST PATRICK', 'OSGOODE', 'ST ANDREW', 'UNION',
    'KING', 'QUEEN', 'DUNDAS', 'COLLEGE', 'WELLESLEY', 'BLOOR-YONGE',
    'ROSEDALE', 'SUMMERHILL', 'ST CLAIR', 'DAVISVILLE', 'EGLINTON',
    'LAWRENCE', 'YORK MILLS', 'SHEPPARD-YONGE', 'NORTH YORK CENTRE',
    'FINCH', 'KIPLING', 'ISLINGTON', 'ROYAL YORK', 'OLD MILL', 'JANE',
    'RUNNYMEDE', 'HIGH PARK', 'KEELE', 'DUNDAS WEST', 'LANSDOWNE',
    'DUFFERIN', 'OSSINGTON', 'CHRISTIE', 'BATHURST', 'BAY', 'SHERBOURNE',
    'CASTLE FRANK', 'BROADVIEW', 'CHESTER', 'PAPE', 'DONLANDS',
    'GREENWOOD', 'COXWELL', 'WOODBINE', 'MAIN STREET', 'VICTORIA PARK',
    'WARDEN', 'KENNEDY', 'BAYVIEW', 'BESSARION', 'LESLIE', 'DON MILLS',
]
# Note: BLOOR and YONGE are NOT in this list. They are not
# station names by themselves: the station is BLOOR-YONGE
# (already in the list above). Line 1 records call its
# platform BLOOR, Line 2 records call it YONGE BD.
# The aliases below send both platform names to BLOOR-YONGE,
# so the station is counted once, not split in two.

# Short forms, old names and typos found in the data -> real station
aliases = {
    'VMC': 'VAUGHAN METROPOLITAN CENTRE',
    'VAUGHAN MC': 'VAUGHAN METROPOLITAN CENTRE',
    'VAUGHAN METRO CENTRE': 'VAUGHAN METROPOLITAN CENTRE',
    'NORTH YORK CTR': 'NORTH YORK CENTRE',
    'SHEPPARD STATION': 'SHEPPARD-YONGE',
    'TMU': 'DUNDAS',
    'CEDARVALE': 'EGLINTON WEST',
    'LANDOWNE': 'LANSDOWNE',
    'WILSO': 'WILSON',
    'GLENCARIN': 'GLENCAIRN',
    'KILPING': 'KIPLING',
    'MAIN STATION': 'MAIN STREET',
    'BLOOR': 'BLOOR-YONGE',
    'YONGE BD': 'BLOOR-YONGE',
    'YONGE STATION': 'BLOOR-YONGE',
    'SHEPPARD YONGE': 'SHEPPARD-YONGE',
}

# Keyword pairs: (text to search for, clean name to use)
keywords = [(station, station) for station in stations] + list(aliases.items())

# Longest keywords first, so FINCH WEST matches before FINCH
keywords.sort(key=lambda pair: len(pair[0]), reverse=True)

# ---------- Part 4: Match each spelling to a station ----------
def match_station(name):
    n = str(name).strip().upper()
    n = n.replace("'", "").replace(".", "")   # QUEEN'S PARK -> QUEENS PARK
    # Records naming two places are segments, not one station
    if ' TO ' in n or ' AND ' in n or '&' in n:
        return 'SEGMENT / OTHER'
    for keyword, clean_name in keywords:
        if keyword in n:
            return clean_name
    return n  # no station found: keep original (yards, segments)

spellings['clean_name'] = spellings['raw_station'].apply(match_station)

# Check: separate the spellings into four clear groups.
# Segment spellings are counted on their own line, because
# they were labelled SEGMENT / OTHER, not matched to a station.
unmatched = spellings[spellings['raw_station'] == spellings['clean_name']]
already_clean = unmatched[unmatched['raw_station'].isin(stations)]
truly_unmatched = unmatched[~unmatched['raw_station'].isin(stations)]
segment = spellings[spellings['clean_name'] == 'SEGMENT / OTHER']
matched = len(spellings) - len(unmatched) - len(segment)

print("Total spellings:", len(spellings))
print("Matched to a station:", matched)
print("Segment / other (two places):", len(segment))
print("Already clean:", len(already_clean))
print("Truly unmatched (need a decision):", len(truly_unmatched))
print("Check:", matched + len(segment) + len(already_clean) + len(truly_unmatched), "should equal", len(spellings))
print(truly_unmatched)

# ---------- Part 5: Save the fixes file ----------
fixes_file = project_folder / "data" / "station_fixes.csv"
spellings.to_csv(fixes_file, index=False)
print("Fixes file saved with", len(spellings), "spellings")
print(spellings.head(10))

# ---------- Part 6: Apply the fixes ----------
fixes = pd.read_csv(fixes_file)
name_map = dict(zip(fixes['raw_station'], fixes['clean_name']))

real['Station_Clean'] = real['Station'].map(name_map)

print("Rows with no clean name:", real['Station_Clean'].isna().sum())
print("Clean station names now:", real['Station_Clean'].nunique())

# ---------- Part 7: Rank stations again, on clean names ----------
top_clean = real.groupby('Station_Clean')['Min Delay'].sum().sort_values(ascending=False)
print("TOP 10 CLEAN:")
print(top_clean.head(10))

# ---------- Part 8: Reconcile (cleaning must lose nothing) ----------
print("Real delay rows:", len(real))
print("Total delay minutes:", real['Min Delay'].sum())
