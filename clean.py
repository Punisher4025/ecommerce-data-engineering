
import pandas as pd
import numpy as np
import os

# Step 1: Load raw CSV files
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")
orders = pd.read_csv("data/raw/orders.csv")
order_items = pd.read_csv("data/raw/order_items.csv")

print("Raw data loaded successfully!")

# Step 2: Clean text columns
for df in [customers, products, orders]:
    for column in df.select_dtypes(include=["str"]).columns:
        df[column] = df[column].str.strip()
customers["signup_date"] = pd.to_datetime(
    customers["signup_date"], errors="coerce"
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"], errors="coerce"
)

# Check date conversion
if customers["signup_date"].isna().any():
    raise ValueError("Invalid or missing customer signup dates!")

if orders["order_date"].isna().any():
    raise ValueError("Invalid or missing order dates!")

# Step 4: Check primary keys
primary_keys = {
    "customers": (customers, "customer_id"),
    "products": (products, "product_id"),
    "orders": (orders, "order_id"),
    "order_items": (order_items, "order_item_id")
}

for table_name, (df, key) in primary_keys.items():
    if df[key].isna().any() or df[key].duplicated().any():
        raise ValueError(f"Primary key problem in {table_name}!")

print("Primary key checks passed!")

# Step 5: Check foreign key relationships
if not orders["customer_id"].isin(customers["customer_id"]).all():
    raise ValueError("Invalid customer_id found in orders!")

if not order_items["order_id"].isin(orders["order_id"]).all():
    raise ValueError("Invalid order_id found in order_items!")

if not order_items["product_id"].isin(products["product_id"]).all():
    raise ValueError("Invalid product_id found in order_items!")

print("Foreign key checks passed!")

# Step 6: Check numeric business rules
if (order_items["quantity"] <= 0).any():
    raise ValueError("Invalid quantity found!")

if (order_items["unit_price"] < 0).any():
    raise ValueError("Negative unit price found!")

if (order_items["discount"] < 0).any():
    raise ValueError("Negative discount found!")

line_totals = (
    order_items["quantity"] * order_items["unit_price"]
)

if (order_items["discount"] > line_totals).any():
    raise ValueError("Discount exceeds order item value!")

if (products["price"] < 0).any() or (products["cost"] < 0).any():
    raise ValueError("Negative product price or cost found!")

print("Business rule checks passed!")

# Step 7: Save cleaned CSV files
os.makedirs("data/cleaned", exist_ok=True)

tables = {
    "customers": customers,
    "products": products,
    "orders": orders,
    "order_items": order_items
}

for table_name, df in tables.items():
    output_path = f"data/cleaned/{table_name}.csv"
    df.to_csv(output_path, index=False)

    print(f"{table_name}: {len(df)} cleaned records saved")

print("\nAll data cleaned and saved successfully!")
