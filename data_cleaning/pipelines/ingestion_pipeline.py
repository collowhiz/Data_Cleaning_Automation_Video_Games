import pandas as pd
from data_cleaning.helpers.dataframe_helpers import normalize_column_names

def run_ingestion_pipeline(source: str) -> pd.DataFrame:
    if isinstance(source, str):
        df = pd.read_csv(source)
    else:
        df = source.copy()
    df = normalize_column_names(df)
    return df
