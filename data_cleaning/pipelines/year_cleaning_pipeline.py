import pandas as pd
import numpy as np

def run_year_inference_pipeline(df: pd.DataFrame, year_threshold: float = 0.8) -> pd.DataFrame:
    df = df.copy()
    if "year_confidence" not in df.columns:
        df["year_confidence"] = df["year"].apply(lambda x: 1.0 if pd.notnull(x) else 0.0)
    if "final_year" not in df.columns:
        df["final_year"] = df["year"]

    known_years = df[df["year"].notnull()]
    year_map = known_years.groupby("name")["year"].agg(["median", "std"]).to_dict(orient="index")

    for idx, row in df[df["final_year"].isnull()].iterrows():
        name = row["name"]
        if name in year_map:
            med = year_map[name]["median"]
            std_val = year_map[name]["std"]
            conf = 1.0 / (1.0 + (std_val if pd.notnull(std_val) else 0.0))
            if conf >= year_threshold:
                df.at[idx, "final_year"] = med
                df.at[idx, "year_confidence"] = conf

    return df
