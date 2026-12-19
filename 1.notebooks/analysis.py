import pandas as pd

df = pd.read_csv("Data/processed/mutual_funds_clean.csv")
df["date"] = pd.to_datetime(df["date"])

print("Total rows:", len(df))

for fund, group in df.groupby("fund"):
    group = group.sort_values("date")
    start_nav = group.iloc[0]["nav"]
    end_nav = group.iloc[-1]["nav"]
    years = (group.iloc[-1]["date"] - group.iloc[0]["date"]).days / 365.25
    total_return = (end_nav - start_nav) / start_nav * 100
    cagr = ((end_nav / start_nav) ** (1 / years) - 1) * 100
    print(f"{fund} : Total Return = {total_return:.1f}% | CAGR = {cagr:.2f}% | Years = {years:.1f}")