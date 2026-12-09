import sqlite3
import pandas as pd

connection = sqlite3.connect("company.db")
tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", connection)
for table in tables["name"]:
    schema = pd.read_sql_query(f'PRAGMA table_info("{table}")', connection)
    schema.to_csv(f"{table}_schema.csv", index=False)
    print("Exported schema:", table)
connection.close()
