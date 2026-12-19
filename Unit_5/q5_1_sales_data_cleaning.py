# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question    : 5.1 - End-to-End Sales Data Cleaning & Aggregation

"""Builds a messy sales DataFrame (NaN values + 2 duplicate rows), cleans it,
computes Total_Sales with aligned Series arithmetic and prints grouped summaries."""

import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

nan = np.nan
data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                   1011, 1012, 1013, 1014, 1015, 1016],
    "Date":       ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                   "2026-11-07", "2026-11-08", "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12",
                   "2026-11-13", "2026-11-14", "2026-11-15", "2026-11-16"],
    "Region":     ["North", "South", "East", "West", "North", nan, "East", "West",
                   "South", "North", "East", "South", "West", "North", "East", "West"],
    "Category":   ["Electronics", "Furniture", "Electronics", "Stationery", "Furniture", "Stationery",
                   nan, "Electronics", "Stationery", "Electronics", "Furniture", "Electronics",
                   "Stationery", "Furniture", "Electronics", "Stationery"],
    "Product":    ["Laptop", "Chair", "Phone", "Notebook", "Desk", "Pen Set", "Table", "Tablet",
                   "Marker", "Monitor", "Sofa", "Headphones", "Stapler", "Bookshelf", "Camera", "Folder"],
    "Units_Sold": [5, 12, 8, 150, 4, 90, 3, nan, 60, 7, 2, 15, 40, 6, 9, 75],
    "Unit_Price": [55000, 3500, 22000, 45, 12000, 120, 9500, 30000, 35, nan, 28000, 2500, 85, 7800, 41000, 25],
}
df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
# add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[2]], df.iloc[[9]]], ignore_index=True)

print("=== RAW DATA ===")
print(df)
print(f"\nShape: {df.shape} | Duplicates: {df.duplicated().sum()}")
print("\nMissing values per column:")
print(df.isna().sum())

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
print(f"\nAfter removing duplicates: {df.shape}")

for col in ["Units_Sold", "Unit_Price"]:                      # numeric -> median
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:                            # categorical -> mode
    df[col] = df[col].fillna(df[col].mode()[0])
print("Missing values after imputation:", int(df.isna().sum().sum()))

# ---- Series arithmetic with data alignment (aligned on Order_ID index) ----
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price                                         # aligned by index label
df["Total_Sales"] = df["Order_ID"].map(total)

# ---- loc / iloc filtering ----
print("\n=== loc: orders with Total_Sales > 100000 (selected columns) ===")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]])
print("\n=== iloc: first 5 rows, first 4 columns ===")
print(df.iloc[:5, :4])

# ---- Grouped summaries ----
print("\n=== Sales by Region ===")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\n=== Sales by Category ===")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\n=== describe() ===")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
print("\nCleaned data saved to sales_cleaned.csv")
