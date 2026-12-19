import os
import requests
import pandas as pd

funds = {
    "HDFC_Top_100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092
}

os.makedirs("data/raw", exist_ok=True)

for name, code in funds.items():
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)

    data = response.json()

    df = pd.DataFrame(data["data"])

    df.to_csv(f"data/raw/{name}.csv", index=False)

    print(name, "Download Aipoindhi!", len(df), "days data")

print("All funds downloaded successfully!")