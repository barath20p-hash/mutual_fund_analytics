import os, sqlite3, matplotlib.pyplot as plt
conn = sqlite3.connect(os.path.join("sql", "mutual_funds.db"))
rows = conn.execute("SELECT scheme_name, nav FROM nav_clean ORDER BY nav DESC LIMIT 10").fetchall()
conn.close()
names = [r[0][:35] for r in rows][::-1]
navs = [r[1] for r in rows][::-1]
os.makedirs("reports", exist_ok=True)
plt.figure(figsize=(10, 5))
plt.barh(names, navs)
plt.xlabel("NAV")
plt.title("Top 10 Mutual Fund Schemes by NAV")
plt.tight_layout()
out = os.path.join("reports", "top10_nav.png")
plt.savefig(out)
print("Saved chart to", out)
