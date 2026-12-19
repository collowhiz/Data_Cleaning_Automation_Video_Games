import pandas as pd
from data_cleaning.helpers.audit_helpers import generate_publisher_audit_report, generate_year_diagnostic_report

def run_data_validation_pipeline(df: pd.DataFrame) -> dict:
    pub_audits = generate_publisher_audit_report(df)
    year_diagnostics = generate_year_diagnostic_report(df)
    return {
        "publisher_conflicts": pub_audits,
        "unresolved_years": year_diagnostics,
        "total_missing_publishers": int(df["publisher"].isnull().sum()),
        "total_missing_years": int(df["year"].isnull().sum())
    }
