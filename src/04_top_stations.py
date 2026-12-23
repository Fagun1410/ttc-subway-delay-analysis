import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_file = project_folder / "data" / "ttc_subway_delays.csv"
df = pd.read_csv(data_file)

real = df[df['Min Delay'] > 0]

top_stations = real.groupby('Station')['Min Delay'].sum().sort_values(ascending=False)
print(top_stations.head(10))