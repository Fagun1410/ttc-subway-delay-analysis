import pandas as pd

df = pd.read_csv('../data/ttc_subway_delays.csv')

print(df['Min Delay'].describe())
print('Zero-minute records:', (df['Min Delay'] == 0).sum())
print('Real delays:', (df['Min Delay'] > 0).sum())
print('Longest delay:', df['Min Delay'].max())