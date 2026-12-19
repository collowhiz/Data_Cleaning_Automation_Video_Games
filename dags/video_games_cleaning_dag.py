"""
Airflow 3 Asset-driven pipeline for Video Games Data Cleaning.
Heavy imports are deferred inside each @asset task function so DAG parsing stays fast.
"""

from airflow.sdk import asset


def _uri_to_path(uri: str) -> str:
    """Convert a file:// asset URI into a local filesystem path."""
    from urllib.parse import urlparse

    parsed = urlparse(uri)
    return parsed.path if parsed.scheme == "file" else uri


@asset(
    dag_id="video_games_cleaning_pipeline",
    uri="file:///opt/airflow/data/ingested_vgsales.csv",
    schedule=None,
    is_paused_upon_creation=False,
    tags=["video-games", "data-cleaning", "etl"],
    description="Ingest raw vgsales.csv, normalize column names, and persist ingested_vgsales.csv.",
)
def ingested_vgsales(self) -> None:
    """Stage 1: Load raw dataset, normalize schema, and write ingested CSV asset."""
    from pathlib import Path
    from data_cleaning.pipelines import run_ingestion_pipeline

    input_path = "/opt/airflow/data/vgsales.csv"
    output_path = Path(_uri_to_path(self.uri))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df = run_ingestion_pipeline(input_path)
    df.to_csv(output_path, index=False)
    print(f"Wrote ingested asset ({len(df)} rows) to {output_path}")


@asset(
    dag_id="video_games_refinement_pipeline",
    uri="file:///opt/airflow/data/refined_vgsales.csv",
    schedule=ingested_vgsales,
    is_paused_upon_creation=False,
    tags=["video-games", "data-cleaning", "etl"],
    description="Run exact publisher lookup, similarity matching, and year inference on ingested_vgsales.",
)
def refined_vgsales(self, ingested_vgsales) -> None:
    """Stage 2: Multi-stage publisher & year inference, writing refined CSV asset."""
    from pathlib import Path
    import pandas as pd
    from data_cleaning import CleaningConfig
    from data_cleaning.pipelines import (
        run_exact_publisher_lookup_pipeline,
        run_full_data_refinement_pipeline,
        run_year_inference_pipeline,
    )

    config = CleaningConfig()
    input_path = _uri_to_path(ingested_vgsales.uri)
    output_path = Path(_uri_to_path(self.uri))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    frame = pd.read_csv(input_path)
    frame = run_exact_publisher_lookup_pipeline(frame)
    frame = run_full_data_refinement_pipeline(
        frame,
        pub_threshold=config.publisher_confidence_threshold,
        year_threshold=config.year_confidence_threshold,
        min_agreement=config.minimum_publisher_agreement,
        weights=config.confidence_weights,
        strong_match_threshold=config.strong_match_threshold,
    )
    frame = run_year_inference_pipeline(
        frame,
        year_threshold=config.year_confidence_threshold,
    )
    frame.to_csv(output_path, index=False)
    print(f"Wrote refined asset ({len(frame)} rows) to {output_path}")


@asset(
    dag_id="video_games_export_pipeline",
    uri="file:///opt/airflow/data/cleaned_vgsales_airflow.csv",
    schedule=refined_vgsales,
    is_paused_upon_creation=False,
    tags=["video-games", "data-cleaning", "etl"],
    description="Build final cleaned DataFrame and export cleaned_vgsales_airflow.csv.",
)
def cleaned_vgsales_airflow(self, refined_vgsales) -> None:
    """Stage 3: Reconstruct final schema/index and export cleaned CSV asset."""
    from pathlib import Path
    import pandas as pd
    from data_cleaning.pipelines import build_final_dataframe, export_cleaned_data

    input_path = _uri_to_path(refined_vgsales.uri)
    output_path = Path(_uri_to_path(self.uri))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    frame = pd.read_csv(input_path)
    final_frame = build_final_dataframe(frame)
    export_cleaned_data(final_frame, str(output_path))
    print(f"Exported cleaned asset ({len(final_frame)} rows) to {output_path}")
