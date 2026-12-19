
import requests
import pandas as pd
from pathlib import Path

funds = {
    "SBI_Large_Cap": (103504, "SBI Large Cap Fund - Regular Plan - Growth"),
    "HDFC_Large_Cap": (102000, "HDFC Large Cap Fund - Regular Plan - Growth Option"),
    "ICICI_Prudential_Large_Cap": (108466, "ICICI Prudential Large Cap Fund (erstwhile Bluechip Fund) - Regular Plan - Growth"),
    "Nippon_India_Large_Cap": (106235, "Nippon India Large Cap Fund - Regular Plan - Growth Option"),
    "Axis_Large_Cap": (112277, "Axis Large Cap Fund - Regular Plan - Growth Option")
}

output_folder = Path("Data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

for fund_name, (code, expected_name) in funds.items():

    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    result = response.json()
    actual_name = result.get("meta", {}).get("scheme_name")

    if actual_name != expected_name:
        print(f"STOP: Scheme name mismatch for {fund_name}")
        print("Expected:", expected_name)
        print("Received:", actual_name)
        continue

    nav_data = result.get("data", [])

    if not nav_data:
        print(f"No NAV data found for {fund_name}")
        continue

    df = pd.DataFrame(nav_data)
    df["scheme_code"] = code
    df["scheme_name"] = actual_name

    file_path = output_folder / f"{fund_name}_NAV.csv"
    df.to_csv(file_path, index=False)

    print(f"\nSaved: {file_path}")
    print("Scheme:", actual_name)
    print("NAV records:", len(df))
    print("Latest NAV:", df.iloc[0].to_dict())

print("\nNAV download process completed.")
