import pandas as pd

df = pd.read_parquet(
    "data/plantvillage/data/train-00000-of-00001.parquet"
)

print("Unique labels:")
print(sorted(df["label"].unique()))

print("\nNumber of classes:")
print(df["label"].nunique())