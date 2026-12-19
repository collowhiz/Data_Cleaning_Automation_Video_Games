import pandas as pd

def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()
    return df

def profile_missing_values(df: pd.DataFrame) -> pd.Series:
    return df.isnull().sum()
