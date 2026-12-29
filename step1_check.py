import pandas as pd

df = pd.read_csv("data/maharashtra.csv", low_memory=False)

print(df.shape)
print(df.columns.tolist())
print(df.head())
print(df.isna().sum())
print(df["Year"].value_counts().sort_index())
