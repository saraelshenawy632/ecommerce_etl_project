import pandas as pd
from pathlib import Path


# ==========================================
# Project Paths
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "Online Retail.xlsx"
)


# ==========================================
# Extract
# ==========================================

def extract() -> pd.DataFrame:

    print("Data loaded successfully!")
    print("Reading:", RAW_FILE)

    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {RAW_FILE}"
        )

    df = pd.read_excel(RAW_FILE)

    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    return df


# ==========================================
# Standalone Execution
# ==========================================

if __name__ == "__main__":
    extract()