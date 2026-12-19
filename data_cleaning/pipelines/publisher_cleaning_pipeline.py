import pandas as pd

def run_exact_publisher_lookup_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "publisher_source" not in df.columns:
        df["publisher_source"] = df["publisher"].apply(lambda x: "original" if pd.notnull(x) else None)

    known = df[df["publisher"].notnull()]

    # Stage 1: Exact (name, platform, year)
    lookup_npy = known.drop_duplicates(subset=["name", "platform", "year"]).set_index(["name", "platform", "year"])["publisher"].to_dict()
    # Stage 2: Exact (name, platform)
    lookup_np = known.drop_duplicates(subset=["name", "platform"]).set_index(["name", "platform"])["publisher"].to_dict()
    # Stage 3: Exact (name)
    lookup_n = known.drop_duplicates(subset=["name"]).set_index("name")["publisher"].to_dict()

    for idx, row in df[df["publisher"].isnull()].iterrows():
        key_npy = (row["name"], row["platform"], row["year"])
        key_np = (row["name"], row["platform"])
        key_n = row["name"]

        if key_npy in lookup_npy:
            df.at[idx, "publisher"] = lookup_npy[key_npy]
            df.at[idx, "publisher_source"] = "exact_lookup_npy"
        elif key_np in lookup_np:
            df.at[idx, "publisher"] = lookup_np[key_np]
            df.at[idx, "publisher_source"] = "exact_lookup_np"
        elif key_n in lookup_n:
            df.at[idx, "publisher"] = lookup_n[key_n]
            df.at[idx, "publisher_source"] = "exact_lookup_n"

    return df
