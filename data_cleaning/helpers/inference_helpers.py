import re
from difflib import SequenceMatcher
import pandas as pd
import numpy as np

def extract_base_name(title: str) -> str:
    if not isinstance(title, str):
        return ""
    clean = re.sub(r'\s*[\[\(].*?[\]\)]', '', title)
    clean = re.split(r'[:\-]', clean)[0]
    clean = re.sub(r'\s*(HD|Remastered|Edition|Vol\.?\s*\d+).*$', '', clean, flags=re.IGNORECASE)
    return clean.strip().lower()

def compute_similarity(str1: str, str2: str) -> float:
    if not str1 or not str2:
        return 0.0
    return SequenceMatcher(None, str1, str2).ratio()

def compute_weighted_confidence(candidate: pd.Series, target: pd.Series, weights: dict) -> float:
    base_sim = compute_similarity(candidate.get("base_name", ""), target.get("base_name", ""))
    genre_sim = 1.0 if candidate.get("genre") == target.get("genre") else 0.0
    plat_sim = 1.0 if candidate.get("platform") == target.get("platform") else 0.0
    
    y_cand = candidate.get("year")
    y_targ = target.get("year")
    if pd.notnull(y_cand) and pd.notnull(y_targ):
        diff = abs(y_cand - y_targ)
        year_sim = max(0.0, 1.0 - (diff / 10.0))
    else:
        year_sim = 0.0

    score = (
        weights.get("base_name", 0.5) * base_sim +
        weights.get("genre", 0.2) * genre_sim +
        weights.get("platform", 0.2) * plat_sim +
        weights.get("year_proximity", 0.1) * year_sim
    )
    return float(score)
