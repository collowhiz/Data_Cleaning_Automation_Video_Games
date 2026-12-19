import pandas as pd

def generate_publisher_audit_report(df: pd.DataFrame) -> pd.DataFrame:
    conflicts = df.groupby("name")["publisher"].nunique()
    conflict_names = conflicts[conflicts > 1].index
    return df[df["name"].isin(conflict_names)].copy()

def generate_year_diagnostic_report(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["year"].isnull()].copy()
