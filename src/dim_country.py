import pandas as pd
import os

# ==============================
# 1. Load Transformed Data
# ==============================

file_path = "data/processed/transformed_sales.csv"

df = pd.read_csv(file_path)

print("Transformed data loaded!")
print("Rows:", len(df))


# ==============================
# 2. Create Country Dimension
# ==============================

countries = (
    df[["Country"]]
    .drop_duplicates()
    .sort_values("Country")
    .reset_index(drop=True)
)


# ==============================
# 3. Create Surrogate Key
# ==============================

countries.insert(
    0,
    "CountryKey",
    range(1, len(countries) + 1)
)


# ==============================
# 4. Validation
# ==============================

print("\n========== DIM COUNTRY ==========")

print("Rows:", len(countries))
print("Columns:", countries.columns.tolist())

print("\nFirst 10 rows:")
print(countries.head(10))

print("\nLast 5 rows:")
print(countries.tail())

print("\nUnique countries:")
print(countries["Country"].nunique())


# ==============================
# 5. Save Dimension
# ==============================

os.makedirs("data/warehouse", exist_ok=True)

output_path = "data/warehouse/dim_country.csv"

countries.to_csv(
    output_path,
    index=False,
    encoding="utf-8"
)

print(f"\nDimCountry saved to: {output_path}")