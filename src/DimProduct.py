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
# 2. Create Product Dimension
# ==============================

dim_product = (
    df[["StockCode", "Description"]]
    .drop_duplicates(subset=["StockCode"])
    .reset_index(drop=True)
)


# ==============================
# 3. Create Surrogate Key
# ==============================

dim_product.insert(
    0,
    "ProductKey",
    range(1, len(dim_product) + 1)
)


# ==============================
# 4. Validation
# ==============================

print("\n========== DIM PRODUCT ==========")

print("Rows:", len(dim_product))
print("Columns:", dim_product.columns.tolist())

print("\nFirst 10 rows:")
print(dim_product.head(10))


# ==============================
# 5. Save Dimension
# ==============================

os.makedirs("data/warehouse", exist_ok=True)

output_path = "data/warehouse/dim_product.csv"

dim_product.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print(f"\nDimProduct saved to: {output_path}")