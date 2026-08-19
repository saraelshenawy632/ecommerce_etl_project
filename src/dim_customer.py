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
# 2. Create Customer Dimension
# ==============================

customers = (
    df[["CustomerID"]]
    .drop_duplicates()
    .sort_values("CustomerID")
    .reset_index(drop=True)
)


# ==============================
# 3. Create Surrogate Key
# ==============================

customers.insert(
    0,
    "CustomerKey",
    range(1, len(customers) + 1)
)


# ==============================
# 4. Validation
# ==============================

print("\n========== DIM CUSTOMER ==========")

print("Rows:", len(customers))
print("Columns:", customers.columns.tolist())

print("\nFirst 10 rows:")
print(customers.head(10))

print("\nUnknown Customer:")
print(customers[customers["CustomerID"] == -1])


# ==============================
# 5. Save Dimension
# ==============================

os.makedirs("data/warehouse", exist_ok=True)

output_path = "data/warehouse/dim_customer.csv"

customers.to_csv(
    output_path,
    index=False,
    encoding="utf-8"
)

print(f"\nDimCustomer saved to: {output_path}")