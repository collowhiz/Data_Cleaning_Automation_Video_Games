from dataclasses import dataclass, field
from typing import Dict, List, Optional

@dataclass
class CleaningConfig:
    input_path: str = "vgsales.csv"
    output_path: str = "cleaned_vgsales.csv"
    publisher_confidence_threshold: float = 0.7
    year_confidence_threshold: float = 0.8
    minimum_publisher_agreement: float = 0.7
    strong_match_threshold: float = 0.6
    confidence_weights: Dict[str, float] = field(default_factory=lambda: {
        "base_name": 0.5,
        "genre": 0.2,
        "platform": 0.2,
        "year_proximity": 0.1
    })
    target_columns: List[str] = field(default_factory=lambda: [
        "rank", "name", "platform", "year", "genre", "publisher",
        "na_sales", "eu_sales", "jp_sales", "other_sales", "global_sales"
    ])

SETTINGS = CleaningConfig()
