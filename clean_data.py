import pandas as pd

df = pd.read_csv("retail_store_sales.csv")

print("BEFORE cleaning:")
print(df.isnull().sum())
# Fix 1: Discount Applied — missing means "no discount", so fill with False
df["Discount Applied"] = df["Discount Applied"].fillna(False)

print("\nAfter fixing Discount Applied:")
print(df["Discount Applied"].isnull().sum(), "missing values remain")
# Fix 2: Price Per Unit — recompute from Total Spent ÷ Quantity where both exist
mask = df["Price Per Unit"].isnull() & df["Total Spent"].notnull() & df["Quantity"].notnull()
df.loc[mask, "Price Per Unit"] = df.loc[mask, "Total Spent"] / df.loc[mask, "Quantity"]

# Fix 3: Quantity — recompute from Total Spent ÷ Price Per Unit where both exist
mask2 = df["Quantity"].isnull() & df["Total Spent"].notnull() & df["Price Per Unit"].notnull()
df.loc[mask2, "Quantity"] = round(df.loc[mask2, "Total Spent"] / df.loc[mask2, "Price Per Unit"])

print("\nAfter recomputing Price Per Unit and Quantity:")
print(df[["Price Per Unit", "Quantity"]].isnull().sum())

# Fix 4: Quantity — fallback: fill remaining missing with median Quantity per Category
df["Quantity"] = df["Quantity"].fillna(df.groupby("Category")["Quantity"].transform("median"))

print("\nAfter fallback-fixing Quantity:")
print(df["Quantity"].isnull().sum(), "missing values remain")

# Fix 5: Total Spent — recompute as Price Per Unit × Quantity for any still-missing rows
mask3 = df["Total Spent"].isnull()
df.loc[mask3, "Total Spent"] = df.loc[mask3, "Price Per Unit"] * df.loc[mask3, "Quantity"]

print("\nAfter fixing Total Spent:")
print(df["Total Spent"].isnull().sum(), "missing values remain")

# Fix 6: Item — fill remaining missing values with "Unknown"
df["Item"] = df["Item"].fillna("Unknown")

print("\nAfter fixing Item:")
print(df["Item"].isnull().sum(), "missing values remain")

# Final check: confirm the whole dataset is clean
print("\n=== FINAL CHECK: All missing values ===")
print(df.isnull().sum())

# Save the cleaned dataset
df.to_csv("retail_store_sales_cleaned.csv", index=False)
print("\nCleaned file saved as retail_store_sales_cleaned.csv")