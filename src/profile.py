import pandas as pd

file_path = "data/raw/Online Retail.xlsx"

df = pd.read_excel(file_path)

print("========== DATA PROFILE ==========")

print("\nShape:")
print(df.shape)

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nMissing percentage:")
print((df.isnull().sum() / len(df) * 100).round(2))

print("\nUnique values:")
print(df.nunique())

print("\nQuantity statistics:")
print(df["Quantity"].describe())

print("\nUnitPrice statistics:")
print(df["UnitPrice"].describe())

print("\nCountries:")
print(df["Country"].nunique())

print("\nTop 10 countries:")
print(df["Country"].value_counts().head(10))

print("\nInvoiceNo examples:")
print(df["InvoiceNo"].astype(str).head(20).tolist())
print("\nInvoices starting with C:")

c_invoices = df[df["InvoiceNo"].astype(str).str.startswith("C")]

print("Count:", len(c_invoices))

print("\nSample:")
print(c_invoices.head(10))

print("\nNegative quantities:")
print((df["Quantity"] < 0).sum())

print("\nNegative prices:")
print((df["UnitPrice"] < 0).sum())


negative_qty = df[df["Quantity"] < 0]

print("\nNegative Quantity Analysis:")
print("Total negative rows:", len(negative_qty))

print("\nNegative rows with C invoice:")
print(
    negative_qty["InvoiceNo"]
    .astype(str)
    .str.startswith("C")
    .sum()
)

print("\nNegative rows without C invoice:")
print(
    (~negative_qty["InvoiceNo"]
     .astype(str)
     .str.startswith("C"))
    .sum()
)
print("\nRows with negative UnitPrice:")
print(df[df["UnitPrice"] < 0])
duplicates = df[df.duplicated(keep=False)]

print("\nDuplicate rows analysis:")
print("Rows involved in duplicates:", len(duplicates))

print("\nSample duplicates:")
print(duplicates.sort_values(
    ["InvoiceNo", "StockCode", "InvoiceDate"]
).head(20))


duplicate_count = df.duplicated().sum()

print("Duplicate rows found:", duplicate_count)

df = df.drop_duplicates()

print("Rows after removing duplicates:", len(df))

print("\nMissing Description:")
print(df[df["Description"].isna()].head(10))

print("\nMissing CustomerID:")
print(df[df["CustomerID"].isna()].head(10))
print("\nRows with both CustomerID and Description missing:")
print(
    df[
        df["CustomerID"].isna() &
        df["Description"].isna()
    ].shape[0]
)

missing_desc = df[df["Description"].isna()]

print("Missing Description rows:", len(missing_desc))

print("\nUnitPrice:")
print(missing_desc["UnitPrice"].value_counts().head())

print("\nQuantity:")
print(missing_desc["Quantity"].value_counts().head(20))

print("\nInvoice type:")
print(
    missing_desc["InvoiceNo"]
    .astype(str)
    .str.startswith("C")
    .value_counts()
)