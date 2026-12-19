import sqlite3
import pandas as pd
import os

# Connect to database
conn = sqlite3.connect("Data/mutual_fund.db")

folder = "Data/processed"

# Load CSV files into database tables
for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)
        df = pd.read_csv(path)

        table_name = file.replace(".csv", "")

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(table_name, "table created successfully!")

conn.close()

print("Database creation completed!")