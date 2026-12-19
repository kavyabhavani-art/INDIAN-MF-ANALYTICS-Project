
import requests

funds = {
    "SBI_Large_Cap": 103504,
    "HDFC_Large_Cap": 102000,
    "ICICI_Prudential_Large_Cap": 108466,
    "Nippon_India_Large_Cap": 106235,
    "Axis_Large_Cap": 112277
}

for fund, code in funds.items():
    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        result = response.json()

        meta = result.get("meta", {})
        nav_data = result.get("data", [])

        print("\nFund:", fund)
        print("Requested code:", code)
        print("API scheme name:", meta.get("scheme_name"))
        print("API scheme code:", meta.get("scheme_code"))
        print("NAV records:", len(nav_data))

        if nav_data:
            print("Latest NAV record:", nav_data[0])
        else:
            print("WARNING: No NAV records found.")

    except Exception as error:
        print("\nERROR:", fund, error)
