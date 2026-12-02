import pandas as pd
import numpy as np

# Load Amazon dataset
df = pd.read_csv("data/amazon.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Dataset shape
print("\nDATASET SIZE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())