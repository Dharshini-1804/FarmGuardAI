import pandas as pd

splits = {
    "Training": "data/plantvillage/data/train-00000-of-00001.parquet",
    "Validation": "data/plantvillage/data/validation-00000-of-00001.parquet",
    "Testing": "data/plantvillage/data/test-00000-of-00001.parquet"
}

for split_name, file_path in splits.items():
    df = pd.read_parquet(file_path)

    print(f"\n{split_name} Dataset")
    print("-" * 35)
    print(df["label"].value_counts().sort_index())
    print("Total images:", len(df))