import sqlite3

conn = sqlite3.connect("Data/mutual_fund.db")
cursor = conn.cursor()

# Display all tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table';
""")

tables = cursor.fetchall()

print("Tables in database:")

for table in tables:
    print("\nTable:", table[0])

    cursor.execute(f"PRAGMA table_info('{table[0]}')")
    columns = cursor.fetchall()

    print("Columns:")
    for column in columns:
        print(column[1], "-", column[2])

conn.close()