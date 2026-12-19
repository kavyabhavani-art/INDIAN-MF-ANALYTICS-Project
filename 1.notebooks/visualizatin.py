import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Data/processed/mutual_funds_clean.csv")
df["date"] = pd.to_datetime(df["date"])

cutoff = df["date"].max() - pd.DateOffset(years=5)
df5 = df[df["date"] >= cutoff]

plt.figure(figsize=(12, 6))
for fund, group in df5.groupby("fund"):
    group = group.sort_values("date")
    normalized = group["nav"] / group.iloc[0]["nav"] * 100
    plt.plot(group["date"], normalized, label=fund)

plt.title("Large Cap Funds - Last 5 Years - Growth of Rs.100")
plt.xlabel("Year")
plt.ylabel("Value (Rs.100 -> ?)")
plt.legend()
plt.grid(True)
plt.savefig("reports/funds_growth_5yr.png")
plt.show()
print("Graph Saved!")