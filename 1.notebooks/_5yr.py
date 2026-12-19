import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Data/processed/mutual_funds_clean.csv")
df["date"] = pd.to_datetime(df["date"])

cutoff = df["date"].max() - pd.DateOffset(years=5)
df5 = df[df["date"] >= cutoff]

for fund, group in df5.groupby("fund"):
    group = group.sort_values("date")
    start = group.iloc[0]["nav"]
    end = group.iloc[-1]["nav"]
    cagr = ((end/start)**(1/5)-1)*100
    print(f"{fund} : 5-Year CAGR = {cagr:.2f}%")