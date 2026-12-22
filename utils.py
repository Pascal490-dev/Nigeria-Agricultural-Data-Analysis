import pandas as pd
import os

# Function 1: Load dataset
def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print("Dataset loaded successfully!")
        return df

    except FileNotFoundError:
        print("Error: File not found. Check the file path.")
        return None

    except Exception as e:
        print("An error occurred:", e)
        return None

# Function 2: Validate dataset
def validate_data(df):
    required_columns = [
        'year',
        'state',
        'crop',
        'area_harvested_ha',
        'production_tonnes',
        'yield_tonnes_per_ha',
        'estimated_farmgate_price_ngn_per_tonne',
        'data_status'
    ]

    if df is None:
        print("Error: No dataset provided.")
        return False

    if df.empty:
        print("Error: Dataset is empty.")
        return False

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return False

    print("Dataset validation successful!")
    return True

# Function 3: Calculate key metrics
def calculate_metrics(df):
    if df is None or df.empty:
        print("Error: Cannot calculate metrics from an empty dataset.")
        return None

    metrics = {
        "Total Production (tonnes)": df['production_tonnes'].sum(),
        "Total Harvested Area (ha)": df['area_harvested_ha'].sum(),
        "Average Yield (tonnes/ha)": df['yield_tonnes_per_ha'].mean()
    }

    return metrics

# Function 4: Flag suspicious rows
def flag_suspicious_rows(df):
    suspicious_rows = []

    for index, row in df.iterrows():
        reasons = []

        if row['area_harvested_ha'] < 0:
            reasons.append("Negative harvested area")

        if row['production_tonnes'] < 0:
            reasons.append("Negative production")

        if row['yield_tonnes_per_ha'] < 0:
            reasons.append("Negative yield")

        if row['estimated_farmgate_price_ngn_per_tonne'] < 0:
            reasons.append("Negative farmgate price")

        if row['area_harvested_ha'] == 0 and row['production_tonnes'] > 0:
            reasons.append("Production recorded with zero harvested area")

        if reasons:
            suspicious_rows.append({
                "row_index": index,
                "reasons": ", ".join(reasons)
            })

    return pd.DataFrame(
    suspicious_rows,
    columns=["row_index", "reasons"]
)
