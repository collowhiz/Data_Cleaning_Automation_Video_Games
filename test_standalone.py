"""
Standalone Test Script — Runs Video Games Cleaning Pipeline directly in Python outside Airflow.
"""

import os
import pandas as pd
from data_cleaning import run_video_games_cleaning_pipeline, CleaningConfig

def main():
    print("🚀 Testing Data Cleaning Pipeline (Standalone / Outside Airflow)...")
    
    input_csv = "data/vgsales.csv"
    output_csv = "data/cleaned_vgsales_standalone.csv"
    
    os.makedirs("data", exist_ok=True)
    
    if not os.path.exists(input_csv):
        print("Creating sample raw dataset at " + input_csv + "...")
        sample_data = pd.DataFrame({
            "Rank": [1, 2, 3, 4, 5],
            "Name": ["Wii Sports", "Super Mario Bros.", "Mario Kart Wii", "FIFA Soccer 2004", "Pokemon Red / Pokemon Blue"],
            "Platform": ["Wii", "NES", "Wii", "PS2", "GB"],
            "Year": [2006, 1985, 2008, 2003, 1996],
            "Genre": ["Sports", "Platform", "Racing", "Sports", "Role-Playing"],
            "Publisher": ["Nintendo", None, "Nintendo", "Electronic Arts", None],
            "NA_Sales": [41.49, 29.08, 15.85, 1.50, 11.27],
            "EU_Sales": [29.02, 3.58, 12.88, 1.20, 8.89],
            "JP_Sales": [3.77, 6.81, 3.79, 0.10, 10.22],
            "Other_Sales": [8.46, 0.77, 3.31, 0.30, 1.00],
            "Global_Sales": [82.74, 40.24, 35.82, 3.10, 31.37]
        })
        sample_data.to_csv(input_csv, index=False)
    
    config = CleaningConfig(
        input_path=input_csv,
        output_path=output_csv,
        publisher_confidence_threshold=0.7,
        year_confidence_threshold=0.8
    )
    
    results = run_video_games_cleaning_pipeline(source=input_csv, config=config)
    
    final_df = results["final_df"]
    print("")
    print("✅ Standalone Test Complete!")
    print("Cleaned DataFrame Shape: " + str(final_df.shape))
    print("Output File: " + output_csv)
    print("")
    print(final_df)

if __name__ == "__main__":
    main()
