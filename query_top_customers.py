import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect("ecom.db")

# Read and execute the SQL query
with open("query.sql", "r") as f:
    query = f.read()

df = pd.read_sql_query(query, conn)

# Display results
print("Top 10 Customers by Total Spending:")
print(df.to_string(index=False))

conn.close() 