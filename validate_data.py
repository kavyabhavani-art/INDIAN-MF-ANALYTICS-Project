import pandas as pd

funds = pd.read_csv("Data/raw/01_fund_master.csv")
nav = pd.read_csv("Data/raw/02_nav_history.csv")

print("UNIQUE FUND HOUSES:")
print(funds["fund_house"].unique())

print("\nCATEGORIES:")
print(funds["category"].unique())

print("\nSUB-CATEGORIES:")
print(funds["sub_category"].unique())

print("\nRISK CATEGORIES:")
print(funds["risk_category"].unique())

master_codes = set(funds["amfi_code"])
nav_codes = set(nav["amfi_code"])

missing = master_codes - nav_codes

print("\nAMFI CODE VALIDATION")
print("Fund master codes:", len(master_codes))
print("NAV codes:", len(nav_codes))
print("Missing codes:", missing)
print("Validation successful:", len(missing) == 0)