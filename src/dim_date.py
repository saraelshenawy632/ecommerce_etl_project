import pandas as pd
import os

# ==============================
# 1. Load Transformed Data
# ==============================

file_path = "data/processed/transformed_sales.csv"

df = pd.read_csv(file_path)

print("Transformed data loaded!")


# ==============================
# 2. Prepare Date
# ==============================

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

min_date = df["InvoiceDate"].min().normalize()
max_date = df["InvoiceDate"].max().normalize()


# ==============================
# 3. Create Date Range
# ==============================

dates = pd.date_range(
    start=min_date,
    end=max_date,
    freq="D"
)

dim_date = pd.DataFrame({
    "Date": dates
})


# ==============================
# 4. Create Date Attributes
# ==============================

dim_date["DateKey"] = (
    dim_date["Date"]
    .dt.strftime("%Y%m%d")
    .astype(int)
)

dim_date["Year"] = dim_date["Date"].dt.year

dim_date["Month"] = dim_date["Date"].dt.month

dim_date["MonthName"] = (
    dim_date["Date"]
    .dt.month_name()
)

dim_date["Quarter"] = (
    "Q" +
    dim_date["Date"]
    .dt.quarter
    .astype(str)
)

dim_date["Day"] = dim_date["Date"].dt.day

dim_date["DayName"] = (
    dim_date["Date"]
    .dt.day_name()
)


# ==============================
# 5. Reorder Columns
# ==============================

dim_date = dim_date[
    [
        "DateKey",
        "Date",
        "Year",
        "Month",
        "MonthName",
        "Quarter",
        "Day",
        "DayName"
    ]
]


# ==============================
# 6. Validation
# ==============================

print("\n========== DIM DATE ==========")

print("Rows:", len(dim_date))
print("Columns:", dim_date.columns.tolist())

print("\nFirst 10 rows:")
print(dim_date.head(10))

print("\nLast 5 rows:")
print(dim_date.tail())


# ==============================
# 7. Save Dimension
# ==============================

os.makedirs("data/warehouse", exist_ok=True)

output_path = "data/warehouse/dim_date.csv"

dim_date.to_csv(
    output_path,
    index=False,
    encoding="utf-8"
)

print(f"\nDimDate saved to: {output_path}")