import pandas as pd

def build_final_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    cols = ["rank", "name", "platform", "year", "genre", "publisher",
            "na_sales", "eu_sales", "jp_sales", "other_sales", "global_sales"]
    
    out_df = df.copy()
    if "final_publisher" in out_df.columns:
        out_df["publisher"] = out_df["final_publisher"]
    if "final_year" in out_df.columns:
        out_df["year"] = out_df["final_year"]

    existing_cols = [c for c in cols if c in out_df.columns]
    final_df = out_df[existing_cols].copy()
    
    if "rank" in final_df.columns:
        final_df = final_df.set_index("rank")
    return final_df

def export_cleaned_data(df: pd.DataFrame, output_path: str):
    df.to_csv(output_path, index=True if df.index.name == "rank" else False)
