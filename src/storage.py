import pandas as pd

def save_to_parquet(df, path="data/tweets.parquet"):
    df.to_parquet(path, index=False)
    print(f"Saved to {path}")