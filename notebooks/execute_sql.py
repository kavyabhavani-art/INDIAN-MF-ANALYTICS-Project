import sqlite3

# Connect to database
conn = sqlite3.connect("Data/mutual_fund.db")
cursor = conn.cursor()

# Read SQL file
with open("Sql/mutual_fund_queries.sql", "r") as file:
    sql_queries = file.read()

# Separate queries
queries = sql_queries.split(";")

# Execute queries
for i, query in enumerate(queries, start=1):

    if query.strip():
        print("\nQuery", i, "Result:")

        cursor.execute(query)

        if cursor.description:
            print("Columns:", [col[0] for col in cursor.description])
            results = cursor.fetchmany(10)

            for row in results:
                print(row)
        else:
            print("Executed successfully!")

conn.close()

print("\nAll SQL queries executed!")