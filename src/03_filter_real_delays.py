import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_file = project_folder / "data" / "ttc_subway_delays.csv"
df = pd.read_csv(data_file)

real = df[df['Min Delay'] > 0]

print('Real delay records:', len(real))
print('Total delay minutes:', real['Min Delay'].sum())
print('Average real delay:', real['Min Delay'].mean())
print('Average if we included zeros:', df['Min Delay'].mean())