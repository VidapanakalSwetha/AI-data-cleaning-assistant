import pandas as pd

# Load the dataset — replace with your actual CSV filename
df = pd.read_csv("retail_store_sales.csv")

# 1. Basic structure: rows, columns, data types
print("=== Dataset Info ===")
print(df.info())

# 2. Missing values per column
print("\n=== Missing Values per Column ===")
print(df.isnull().sum())

# 3. A few sample rows that have missing values
print("\n=== Sample Rows With Missing Data ===")
print(df[df.isnull().any(axis=1)].head(3))

# 4. Duplicate rows count
print("\n=== Duplicate Rows ===")
print(df.duplicated().sum())

# 5. Check rows where the math doesn't add up
print("\n=== Rows Where Total Spent ≠ Quantity × Price ===")
check = df.dropna(subset=["Price Per Unit", "Quantity", "Total Spent"])
mismatch = check[abs(check["Total Spent"] - (check["Quantity"] * check["Price Per Unit"])) > 0.01]
print(f"Mismatched rows: {len(mismatch)}")
print(mismatch.head(3))