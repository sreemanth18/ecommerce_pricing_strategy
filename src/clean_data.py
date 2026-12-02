import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/amazon.csv")

print("Original Dataset:", df.shape)

# Clean actual price
df["actual_price"] = (
    df["actual_price"].astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["actual_price"] = pd.to_numeric(df["actual_price"], errors="coerce")

# Clean discounted price
df["discounted_price"] = (
    df["discounted_price"].astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["discounted_price"] = pd.to_numeric(df["discounted_price"], errors="coerce")

# Clean discount percentage
df["discount_percentage"] = (
    df["discount_percentage"].astype(str)
    .str.replace("%", "", regex=False)
)
df["discount_percentage"] = pd.to_numeric(
    df["discount_percentage"], errors="coerce"
)

# Clean rating
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# Clean rating count
df["rating_count"] = (
    df["rating_count"].astype(str)
    .str.replace(",", "", regex=False)
)
df["rating_count"] = pd.to_numeric(
    df["rating_count"], errors="coerce"
)

# Remove missing ratings and rating counts
df = df.dropna(subset=["rating", "rating_count"])

# Remove duplicate products
df = df.drop_duplicates(subset=["product_id"], keep="first")

# Split category
parts = df["category"].astype(str).str.split(
    "|", n=1, expand=True, regex=False
)
df["main_category"] = parts[0]
df["sub_category"] = parts[1]

# Add discount amount
df["discount_amount"] = (
    df["actual_price"] - df["discounted_price"]
)

# Save cleaned dataset
df.to_csv("data/amazon_cleaned.csv", index=False)

print("\nCLEANING COMPLETED!")
print("Cleaned Dataset:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nCleaned Data Preview:")
print(df.head())