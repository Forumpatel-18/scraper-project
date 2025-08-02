import pandas as pd

def clean_and_normalize(data):
    df = pd.DataFrame(data)
    df.drop_duplicates(subset="content", inplace=True)
    df.dropna(subset=["content"], inplace=True)
    df["content"] = df["content"].str.replace(r"[^a-zA-Z0-9\s#@]", "", regex=True) 
    return df