
import pandas as pd
import numpy as np

# Load the extracted CSV files
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")
orders = pd.read_csv("data/raw/orders.csv")
order_items = pd.read_csv("data/raw/order_items.csv")

# Store all tables in a dictionary
tables = {
    "customers": customers,
    "products": products,
    "orders": orders,
    "order_items": order_items
}

# Check each table
for table_name, df in tables.items():

    print("\n" + "=" * 50)
    print(f"TABLE: {table_name.upper()}")
    print("=" * 50)

    # Number of rows and columns
    print("Shape:", df.shape)

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Duplicate rows
    print("\nDuplicate rows:", df.duplicated().sum())

    # Column data types
    print("\nData types:")
    print(df.dtypes)

    # Numeric column summary
    print("\nNumeric summary:")
    print(df.select_dtypes(include=np.number).describe())
