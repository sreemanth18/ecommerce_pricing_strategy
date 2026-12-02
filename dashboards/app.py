import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="E-commerce Pricing Strategy",
    page_icon="🛒",
    layout="wide"
)

# Load cleaned data
df = pd.read_csv("data/amazon_cleaned.csv")

# Title
st.title("🛒 E-commerce Pricing Strategy Dashboard")
st.write("Amazon India - Discount and Demand Analysis")

# Category filter
categories = ["All Categories"] + sorted(
    df["main_category"].dropna().unique().tolist()
)

selected_category = st.selectbox(
    "Select Product Category",
    categories
)

if selected_category != "All Categories":
    filtered_df = df[
        df["main_category"] == selected_category
    ].copy()
else:
    filtered_df = df.copy()

# KPI Cards
st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Discount",
    f"{filtered_df['discount_percentage'].mean():.2f}%"
)

col2.metric(
    "Median Price",
    f"₹{filtered_df['actual_price'].median():,.2f}"
)

col3.metric(
    "Average Rating",
    f"{filtered_df['rating'].mean():.2f} / 5"
)

st.divider()

# Discount bands
filtered_df["discount_band"] = pd.cut(
    filtered_df["discount_percentage"],
    bins=[-1, 20, 40, 60, 80, 101],
    labels=["0-20%", "20-40%", "40-60%", "60-80%", "80%+"]
)

# Category analysis
st.subheader("1. Category-wise Discount Analysis")

category_data = filtered_df.groupby(
    "main_category"
)["discount_percentage"].median().sort_values(
    ascending=False
)

st.bar_chart(category_data)

# Demand analysis
st.subheader("2. Discount vs Demand")

demand_data = filtered_df.groupby(
    "discount_band",
    observed=True
)["rating_count"].median()

st.line_chart(demand_data)

# Rating analysis
st.subheader("3. Discount vs Product Rating")

fig, ax = plt.subplots(figsize=(10, 5))

sns.scatterplot(
    data=filtered_df,
    x="discount_percentage",
    y="rating",
    alpha=0.6,
    ax=ax
)

ax.set_xlabel("Discount Percentage")
ax.set_ylabel("Product Rating")
ax.set_title("Discount vs Rating")

st.pyplot(fig)
plt.close(fig)

# Over-discounted products
st.subheader("4. Over-Discounted Products")

category_median = filtered_df.groupby(
    "main_category"
)["rating_count"].transform("median")

over_discounted = filtered_df[
    (filtered_df["discount_percentage"] > 60) &
    (filtered_df["rating_count"] < category_median) &
    (filtered_df["rating"] < 4.0)
]

st.dataframe(
    over_discounted[
        ["product_name", "main_category",
         "discount_percentage", "rating", "rating_count"]
    ],
    use_container_width=True
)

st.caption(
    "Note: Rating count is used as a demand proxy. "
    "It does not represent actual units sold."
)

st.success("Dashboard loaded successfully!")