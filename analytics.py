
import pandas as pd
import numpy as np
import os

# Load cleaned data
customers = pd.read_csv("data/cleaned/customers.csv")
products = pd.read_csv("data/cleaned/products.csv")
orders = pd.read_csv("data/cleaned/orders.csv")
order_items = pd.read_csv("data/cleaned/order_items.csv")

# Convert date column
orders["order_date"] = pd.to_datetime(orders["order_date"])

# Join order items with orders and products
sales = order_items.merge(
    orders,
    on="order_id",
    how="inner"
)

sales = sales.merge(
    products[["product_id", "product_name", "category", "cost"]],
    on="product_id",
    how="inner"
)

# Calculate revenue and profit
sales["gross_sales"] = (
    sales["quantity"] * sales["unit_price"]
)

sales["net_revenue"] = (
    sales["gross_sales"] - sales["discount"]
)

sales["total_cost"] = (
    sales["quantity"] * sales["cost"]
)

sales["gross_profit"] = (
    sales["net_revenue"] - sales["total_cost"]
)

# Exclude cancelled orders from recognized sales
sales.loc[
    sales["order_status"].str.lower() == "cancelled",
    ["net_revenue", "gross_profit"]
] = 0

# Save detailed sales data
os.makedirs("data/curated", exist_ok=True)

sales.to_csv(
    "data/curated/sales_detail.csv",
    index=False
)

# Calculate overall business metrics
total_revenue = sales["net_revenue"].sum()
total_orders = orders[
    orders["order_status"].str.lower() != "cancelled"
]["order_id"].nunique()

total_units = sales.loc[
    sales["order_status"].str.lower() != "cancelled",
    "quantity"
].sum()

total_discount = sales["discount"].sum()
total_profit = sales["gross_profit"].sum()

aov = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

print("\n========== BUSINESS KPIs ==========")
print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Units Sold:", total_units)
print("Total Discounts:", round(total_discount, 2))
print("Gross Profit:", round(total_profit, 2))
print("Average Order Value:", round(aov, 2))

# Product-wise revenue
product_revenue = (
    sales.groupby("product_name")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== PRODUCT-WISE REVENUE ==========")
print(product_revenue)

# Category-wise revenue
category_revenue = (
    sales.groupby("category")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CATEGORY-WISE REVENUE ==========")
print(category_revenue)

# Monthly revenue
sales["month"] = sales["order_date"].dt.to_period("M").astype(str)

monthly_revenue = (
    sales.groupby("month")["net_revenue"]
    .sum()
    .sort_index()
)

print("\n========== MONTHLY REVENUE ==========")
print(monthly_revenue)

# Save aggregated reports
product_revenue.to_csv(
    "data/curated/product_revenue.csv"
)

category_revenue.to_csv(
    "data/curated/category_revenue.csv"
)

monthly_revenue.to_csv(
    "data/curated/monthly_revenue.csv"
)

print("\nAnalytics completed successfully!")
