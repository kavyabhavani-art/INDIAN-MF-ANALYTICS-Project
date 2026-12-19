import sqlite3
import pandas as pd

df = pd.read_csv("Data/processed/mutual_funds_clean.csv")

conn = sqlite3.connect("mutual_funds.db")
df.to_sql("mutual_funds", conn, if_exists="replace", index=False)

query = "SELECT fund, AVG(nav) as avg_nav, COUNT(*) as total_days FROM mutual_funds GROUP BY fund"
result = pd.read_sql(query, conn)
print(result)
print("SQL Run Aipoindhi!")