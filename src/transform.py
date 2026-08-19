import pandas as pd
from pathlib import Path


def transform(df: pd.DataFrame) -> pd.DataFrame:
    print("Raw data received!")
    print("Original rows:", len(df))

    # ==============================
    # 1. Normalize Data Types
    # ==============================

    df = df.copy()

    df["StockCode"] = (
        df["StockCode"]
        .astype("string")
        .str.strip()
    )

    df["InvoiceNo"] = (
        df["InvoiceNo"]
        .astype("string")
        .str.strip()
    )

    df["Country"] = (
        df["Country"]
        .astype("string")
        .str.strip()
    )

    # ==============================
    # 2. Remove Exact Duplicates
    # ==============================

    duplicate_count = df.duplicated().sum()

    print("Duplicate rows found:", duplicate_count)

    df = df.drop_duplicates().copy()

    print("Rows after removing duplicates:", len(df))

    # ==============================
    # 3. Handle Missing Description
    # ==============================

    description_map = (
        df.dropna(subset=["Description"])
        .drop_duplicates("StockCode")
        .set_index("StockCode")["Description"]
    )

    df["Description"] = df["Description"].fillna(
        df["StockCode"].map(description_map)
    )

    print(
        "Missing Description after lookup:",
        df["Description"].isna().sum()
    )

    # ==============================
    # 4. Handle Missing CustomerID
    # ==============================

    df["CustomerID"] = df["CustomerID"].fillna(-1)

    print(
        "Missing CustomerID after transformation:",
        df["CustomerID"].isna().sum()
    )

    # ==============================
    # 5. Create Revenue
    # ==============================

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # ==============================
    # 6. Remove Invalid UnitPrice
    # ==============================

    invalid_price_count = (
        df["UnitPrice"] < 0
    ).sum()

    print(
        "Negative UnitPrice rows:",
        invalid_price_count
    )

    df = df[
        df["UnitPrice"] >= 0
    ].copy()

    print(
        "Rows after removing invalid prices:",
        len(df)
    )

    # ==============================
    # 7. Create Transaction Type
    # ==============================

    df["TransactionType"] = "Sale"

    df.loc[
        df["InvoiceNo"].str.startswith(
            "C",
            na=False
        ),
        "TransactionType"
    ] = "Cancellation"

    print("\nTransaction Type:")
    print(
        df["TransactionType"].value_counts()
    )

    # ==============================
    # 8. Create SalesLineID
    # ==============================

    df.insert(
        0,
        "SalesLineID",
        range(1, len(df) + 1)
    )

    # ==============================
    # 9. Validation
    # ==============================

    print("\n========== TRANSFORM VALIDATION ==========")

    print(
        "Rows:",
        len(df)
    )

    print(
        "Columns:",
        len(df.columns)
    )

    print(
        "Unique StockCodes:",
        df["StockCode"].nunique()
    )

    print(
        "SalesLineID unique:",
        df["SalesLineID"].nunique()
    )

    # ==============================
    # 10. Save Transformed Data
    # ==============================

    output_path = Path(
        "data/processed/transformed_sales.csv"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        output_path,
        index=False
    )

    print(
        "\nTransformed data saved successfully!"
    )

    print(
        "Output path:",
        output_path
    )

    return df


if __name__ == "__main__":
    from src.extract import extract

    raw_df = extract()

    transformed_df = transform(
        raw_df
    )

    print(
        "\nStandalone transform completed:",
        transformed_df.shape
    )