
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    port=3306
)

engine = create_engine(connection_url)

tables = [
    "customers",
    "products",
    "orders",
    "order_items"
]

for table in tables:
    df = pd.read_sql(f"SELECT * FROM `{table}`", engine)

    output_path = f"data/raw/{table}.csv"

    df.to_csv(output_path, index=False)

    print(f"{table}: {len(df)} records extracted")

engine.dispose()

print("\nAll tables extracted successfully!")
