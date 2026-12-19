import pandas as pd
from src.config import SAMPLE_CSV, EXPECTED_COLUMNS


def load_data():

    try:
        data = pd.read_csv(SAMPLE_CSV)
        missing_cols = set(EXPECTED_COLUMNS) - set(data.columns)
        if missing_cols:
            raise ValueError(f"Missing columns: {missing_cols}")
        return data

    except FileNotFoundError:
        print("File not found")

    except pd.errors.EmptyDataError:
        print("CSV file is empty")

