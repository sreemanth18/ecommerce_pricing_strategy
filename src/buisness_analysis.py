import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("data/amazon_cleaned.csv")

# Create chart folder
os.makedirs("reports/charts", exist_ok=True)

# Create discount bands
df["discount_band"] = pd.cut(
    df["discount_percentage"],
    bins=[-1, 20, 40, 60, 80, 101],
    labels=["0-20%", "20-40%", "40-60%", "60-80%", "80%+"]
)

# Create price bands
df["price_band"] = pd.cut(
    df["actual_price"],
    bins=[0, 500, 2000, 10000, float("inf")],
    labels=["Under 500", "500-2000", "2000-10000", "10000+"]
)

# 1. Category Analysis
category_analysis = df.groupby(
    "main_category", observed=True
).agg(
    product_count=("product_id", "count"),
    median_discount=("discount_percentage", "median"),
    median_demand=("rating_count", "median"),
    average_rating=("rating", "mean")
).sort_values("median_discount", ascending=False)

print("\nCATEGORY ANALYSIS:")
print(category_analysis)

# 2. Discount vs Demand
demand_analysis = df.groupby(
    "discount_band", observed=True
)["rating_count"].median()

print("\nDISCOUNT VS DEMAND:")
print(demand_analysis)

# 3. Discount vs Quality
quality_analysis = df.groupby(
    "discount_band", observed=True
)["rating"].mean()

correlation = df["discount_percentage"].corr(df["rating"])

print("\nAVERAGE RATING BY DISCOUNT:")
print(quality_analysis)
print("\nDiscount and Rating Correlation:", correlation)

# 4. Over-discounted products
category_median = df.groupby(
    "main_category"
)["rating_count"].transform("median")

over_discounted = df[
    (df["discount_percentage"] > 60) &
    (df["rating_count"] < category_median) &
    (df["rating"] < 4.0)
]

print("\nOVER-DISCOUNTED PRODUCTS:")
print(over_discounted[
    ["product_name", "main_category",
     "discount_percentage", "rating", "rating_count"]
].to_string(index=False))

# 5. Category Discount Chart
plt.figure(figsize=(12, 6))
sns.barplot(
    data=category_analysis.reset_index(),
    x="median_discount",
    y="main_category"
)
plt.title("Median Discount by Category")
plt.xlabel("Median Discount (%)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig("reports/charts/category_discount.png")
plt.close()

# 6. Discount vs Demand Chart
plt.figure(figsize=(9, 5))
demand_analysis.plot(marker="o")
plt.title("Discount vs Median Demand")
plt.xlabel("Discount Band")
plt.ylabel("Median Rating Count")
plt.tight_layout()
plt.savefig("reports/charts/discount_demand.png")
plt.close()

# 7. Discount vs Rating Scatter Plot
plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=df,
    x="discount_percentage",
    y="rating",
    alpha=0.5
)
plt.title("Discount Percentage vs Product Rating")
plt.tight_layout()
plt.savefig("reports/charts/discount_rating.png")
plt.close()

# Save analysis results
category_analysis.to_csv("reports/category_analysis.csv")
over_discounted.to_csv("reports/over_discounted_products.csv", index=False)

print("\nBUSINESS ANALYSIS COMPLETED!")
print("Charts saved in reports/charts/")