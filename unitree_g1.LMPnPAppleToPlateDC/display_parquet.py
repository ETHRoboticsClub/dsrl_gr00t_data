import pandas as pd

path = "data/chunk-000/episode_000000.parquet"

df = pd.read_parquet(path)

print(df.columns)
print(df.head(10))