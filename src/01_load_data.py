import pandas as pd

df = pd.read_csv('../data/ttc_subway_delays.csv')

print(df.shape)
print(df.head(3))
print(list(df.columns))