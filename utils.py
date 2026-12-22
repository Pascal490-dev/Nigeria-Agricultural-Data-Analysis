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
