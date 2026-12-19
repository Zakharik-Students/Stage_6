import pandas as pd
from src.config import DATA_DIR, EXPECTED_COLUMNS


def load_data(file: str):
    file_path = DATA_DIR / file
    try:
        data = pd.read_csv(file_path)
        missing_cols = set(EXPECTED_COLUMNS) - set(data.columns)
        if missing_cols:
            raise ValueError(f"Missing columns: {missing_cols}")
        return data

    except FileNotFoundError:
        print("File not found")

    except pd.errors.EmptyDataError:
        print("CSV file is empty")

