import pandas as pd
import sqlite3

df = pd.read_csv("users.csv")


conn = sqlite3.connect("users.db")

df.to_sql("users", conn, if_exists="replace", index=False)


result_df = pd.read_sql("SELECT * FROM users", conn)
print(result_df)

conn.close()
