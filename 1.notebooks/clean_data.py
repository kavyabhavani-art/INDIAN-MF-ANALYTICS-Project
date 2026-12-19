import pandas as pd
import os
import glob

os.makedirs("Data/processed", exist_ok=True)

all_data = []

files = glob.glob("Data/raw/*.csv")
print("Files dorikayi:", files)

for filepath in files:
    name = os.path.basename(filepath).replace(".csv", "")
    df = pd.read_csv(filepath)
    df["fund"] = name
    df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y")
    df["nav"] = df["nav"].astype(float)
    df = df.sort_values("date")
    all_data.append(df)
    print(name, "Clean Aipoindhi!", len(df), "rows")

final_df = pd.concat(all_data)
final_df.to_csv("Data/processed/mutual_funds_clean.csv", index=False)
print("All Cleaned! Saved!")