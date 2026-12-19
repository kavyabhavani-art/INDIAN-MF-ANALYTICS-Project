import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
funds = {
    "HDFC_TOP_100": 125497,
    "SBI_Bluechip":119551,
    "ICICI_Bluechip":120503,
    "Nippon_Large_Cap":118632,
    "Axis_Bluechio":119092
}
os.makedirs("Data/raw", exist_ok=True)

for name, code in funds.items():
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)
    data = response.json()
    print(name, "Download Aipoindhi!", len(data["data"]), "days data")
    df = pd.DataFrame(data["data"])
    df.to_csv(f"Data/raw/{name}.csv", index=False)
 