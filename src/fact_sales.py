import pandas as pd
from pathlib import Path


def load_fact_sales(
    df: pd.DataFrame
) -> pd.DataFrame:

    print("\nTransformed data received!")
    print("Rows:", len(df))

    df = df.copy()

    # ==============================
    # 1. Normalize Fact Keys
    # ==============================

    df["StockCode"] = (
        df["StockCode"]
        .astype("string")
        .str.strip()
    )

    df["Country"] = (
        df["Country"]
        .astype("string")
        .str.strip()
    )

    # Keep CustomerID numeric and consistent
    df["CustomerID"] = pd.to_numeric(
        df["CustomerID"],
        errors="coerce"
    ).fillna(-1)

    # ==============================
    # 2. Load Dimensions
    # ==============================

    dim_product = pd.read_csv(
        "data/warehouse/dim_product.csv"
    )

    dim_customer = pd.read_csv(
        "data/warehouse/dim_customer.csv"
    )

    dim_date = pd.read_csv(
        "data/warehouse/dim_date.csv"
    )

    dim_country = pd.read_csv(
        "data/warehouse/dim_country.csv"
    )

    # ==============================
    # 3. Normalize Dimension Keys
    # ==============================

    dim_product["StockCode"] = (
        dim_product["StockCode"]
        .astype("string")
        .str.strip()
    )

    dim_customer["CustomerID"] = pd.to_numeric(
        dim_customer["CustomerID"],
        errors="coerce"
    ).fillna(-1)

    dim_country["Country"] = (
        dim_country["Country"]
        .astype("string")
        .str.strip()
    )

    # ==============================
    # 4. Product Lookup
    # ==============================

    df = df.merge(
        dim_product[
            [
                "ProductKey",
                "StockCode"
            ]
        ],
        on="StockCode",
        how="left",
        validate="many_to_one"
    )

    print(
        "Missing ProductKey after merge:",
        df["ProductKey"].isna().sum()
    )

    # ==============================
    # 5. Customer Lookup
    # ==============================

    df = df.merge(
        dim_customer[
            [
                "CustomerKey",
                "CustomerID"
            ]
        ],
        on="CustomerID",
        how="left",
        validate="many_to_one"
    )

    print(
        "Missing CustomerKey after merge:",
        df["CustomerKey"].isna().sum()
    )

    # ==============================
    # 6. Date Lookup
    # ==============================

    df["Date"] = pd.to_datetime(
        df["InvoiceDate"],
        errors="coerce"
    ).dt.date

    dim_date["Date"] = pd.to_datetime(
        dim_date["Date"],
        errors="coerce"
    ).dt.date

    df = df.merge(
        dim_date[
            [
                "DateKey",
                "Date"
            ]
        ],
        on="Date",
        how="left",
        validate="many_to_one"
    )

    print(
        "Missing DateKey after merge:",
        df["DateKey"].isna().sum()
    )

    # ==============================
    # 7. Country Lookup
    # ==============================

    df = df.merge(
        dim_country[
            [
                "CountryKey",
                "Country"
            ]
        ],
        on="Country",
        how="left",
        validate="many_to_one"
    )

    print(
        "Missing CountryKey after merge:",
        df["CountryKey"].isna().sum()
    )

    # ==============================
    # 8. Create FactSales
    # ==============================

    fact_sales = df[
        [
            "SalesLineID",
            "InvoiceNo",
            "ProductKey",
            "CustomerKey",
            "DateKey",
            "CountryKey",
            "Quantity",
            "UnitPrice",
            "Revenue",
            "TransactionType"
        ]
    ].copy()

    # ==============================
    # 9. Data Quality Validation
    # ==============================

    print(
        "\n========== FACT SALES =========="
    )

    print(
        "Rows:",
        len(fact_sales)
    )

    print(
        "Columns:",
        fact_sales.columns.tolist()
    )

    missing_product = (
        fact_sales["ProductKey"]
        .isna()
        .sum()
    )

    missing_customer = (
        fact_sales["CustomerKey"]
        .isna()
        .sum()
    )

    missing_date = (
        fact_sales["DateKey"]
        .isna()
        .sum()
    )

    missing_country = (
        fact_sales["CountryKey"]
        .isna()
        .sum()
    )

    print("\nMissing Foreign Keys:")

    print(
        "ProductKey:",
        missing_product
    )

    print(
        "CustomerKey:",
        missing_customer
    )

    print(
        "DateKey:",
        missing_date
    )

    print(
        "CountryKey:",
        missing_country
    )

    # ==============================
    # 10. Fail on Data Quality Issue
    # ==============================

    if missing_product > 0:
        raise ValueError(
            f"Data Quality Error: "
            f"{missing_product} ProductKey values are missing."
        )

    if missing_customer > 0:
        raise ValueError(
            f"Data Quality Error: "
            f"{missing_customer} CustomerKey values are missing."
        )

    if missing_date > 0:
        raise ValueError(
            f"Data Quality Error: "
            f"{missing_date} DateKey values are missing."
        )

    if missing_country > 0:
        raise ValueError(
            f"Data Quality Error: "
            f"{missing_country} CountryKey values are missing."
        )

    # ==============================
    # 11. Save Fact Table
    # ==============================

    output_path = Path(
        "data/warehouse/fact_sales.csv"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fact_sales.to_csv(
        output_path,
        index=False
    )

    print(
        "\nFactSales saved successfully!"
    )

    print(
        "Output path:",
        output_path
    )

    return fact_sales


if __name__ == "__main__":
    transformed_df = pd.read_csv(
        "data/processed/transformed_sales.csv"
    )

    load_fact_sales(
        transformed_df
    )