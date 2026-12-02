
import pandas as pd
from pathlib import Path

# Locate the project's data folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "data"

def extract_csv(filename):
    file_path = DATA_FOLDER / filename

    # Read the CSV file into a pandas DataFrame
    df = pd.read_csv(file_path)

    print(f"Extracted {filename}: {len(df)} rows")
    print(df.head())

    return df


if __name__ == "__main__":
    customers = extract_csv("customers.csv")
    accounts = extract_csv("accounts.csv")
    transactions = extract_csv("transactions.csv")
