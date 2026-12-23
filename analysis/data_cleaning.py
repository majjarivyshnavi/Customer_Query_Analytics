import pandas as pd

def clean(df):
    """Remove duplicate tickets and fill missing values."""
    df = df.drop_duplicates(subset="ticket_id").copy()
    df["priority"] = df["priority"].fillna("Medium").replace("", "Medium")
    df["resolved_date"] = df["resolved_date"].fillna("").replace("", None)
    return df
