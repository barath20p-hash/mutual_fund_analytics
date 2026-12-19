simport os
import sqlite3
import pandas as pd

df = pd.read_csv(os.path.join("data", "processed", "clean_nav.csv"))
db_path = os.path.join("sql", "mutual_funds.db")

conn = sqlite3.connect(db_path)
df.to_sql("nav_clean", conn, if_exists="replace", index=False)
total = conn.execute("SELECT COUNT(*) FROM nav_clean").fetchone()[0]
conn.close()

print(f"Done! {total} rows saved in {db_path}")