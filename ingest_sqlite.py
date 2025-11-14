import pandas as pd
import sqlite3
import os

# Paths
data_dir = "ecommerce_data"
db_path = "ecom.db"

# Connect to SQLite database (creates if not exists)
conn = sqlite3.connect(db_path)

# CSV file names and corresponding table names
csv_table_map = {
    "customers.csv": "customers",
    "products.csv": "products",
    "orders.csv": "orders",
    "order_items.csv": "order_items",
    "reviews.csv": "reviews"
}

# Ingest each CSV into SQLite
for csv_file, table_name in csv_table_map.items():
    file_path = os.path.join(data_dir, csv_file)
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"Imported {table_name} from {csv_file}")
    else:
        print(f"Skipped {csv_file} (not found)")

# Close connection
conn.close()
print("Data ingestion complete. SQLite DB saved as 'ecom.db'.")