import pandas as pd
from data_cleaning.helpers.inference_helpers import extract_base_name, compute_weighted_confidence

def run_full_data_refinement_pipeline(
    df: pd.DataFrame,
    pub_threshold: float = 0.7,
    year_threshold: float = 0.8,
    min_agreement: float = 0.7,
    weights: dict = None,
    strong_match_threshold: float = 0.6,
) -> pd.DataFrame:
    df = df.copy()
    if weights is None:
        weights = {"base_name": 0.5, "genre": 0.2, "platform": 0.2, "year_proximity": 0.1}

    df["base_name"] = df["name"].apply(extract_base_name)
    if "pub_confidence" not in df.columns:
        df["pub_confidence"] = df["publisher"].apply(lambda x: 1.0 if pd.notnull(x) else 0.0)
    if "year_confidence" not in df.columns:
        df["year_confidence"] = df["year"].apply(lambda x: 1.0 if pd.notnull(x) else 0.0)

    known_pubs = df[df["publisher"].notnull()]

    for idx, row in df[df["publisher"].isnull()].iterrows():
        candidates = known_pubs[known_pubs["base_name"] == row["base_name"]]
        if not candidates.empty:
            pub_counts = candidates["publisher"].value_counts(normalize=True)
            top_pub = pub_counts.index[0]
            agreement = pub_counts.iloc[0]

            if agreement >= min_agreement:
                best_cand = candidates[candidates["publisher"] == top_pub].iloc[0]
                conf = compute_weighted_confidence(best_cand, row, weights)
                if conf >= pub_threshold:
                    df.at[idx, "publisher"] = top_pub
                    df.at[idx, "pub_confidence"] = conf
                    df.at[idx, "publisher_source"] = "weighted_similarity_base_name"

    # Fill final columns
    df["final_publisher"] = df["publisher"]
    df["final_year"] = df["year"]
    return df
