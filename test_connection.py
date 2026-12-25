
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

# Read database settings
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# Build connection safely, including special characters in password
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    database=DB_NAME,
    port=3306
)

engine = create_engine(connection_url)

# Test connection
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT COUNT(*) FROM customers")
    )
    print("MySQL connection successful!")
    print("Total customers:", result.scalar())

# Read products using Pandas
df = pd.read_sql("SELECT * FROM products", engine)

print("\nProducts:")
print(df)
