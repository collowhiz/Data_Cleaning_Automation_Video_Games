import pandas as pd
from data_cleaning.config.settings import SETTINGS, CleaningConfig
from data_cleaning.pipelines import (
    run_ingestion_pipeline,
    run_exact_publisher_lookup_pipeline,
    run_full_data_refinement_pipeline,
    run_year_inference_pipeline,
    run_data_validation_pipeline,
    build_final_dataframe,
    export_cleaned_data,
)

def run_video_games_cleaning_pipeline(source=None, config: CleaningConfig = None):
    if config is None:
        config = SETTINGS
    if source is None:
        source = config.input_path

    df = run_ingestion_pipeline(source)
    df = run_exact_publisher_lookup_pipeline(df)
    df = run_year_inference_pipeline(df, year_threshold=config.year_confidence_threshold)
    df = run_full_data_refinement_pipeline(
        df,
        pub_threshold=config.publisher_confidence_threshold,
        year_threshold=config.year_confidence_threshold,
        min_agreement=config.minimum_publisher_agreement,
        weights=config.confidence_weights,
        strong_match_threshold=config.strong_match_threshold,
    )

    validation_reports = run_data_validation_pipeline(df)
    final_df = build_final_dataframe(df)

    if config.output_path:
        export_cleaned_data(final_df, config.output_path)

    return {
        "final_df": final_df,
        "processed_df": df,
        "validation_reports": validation_reports
    }
