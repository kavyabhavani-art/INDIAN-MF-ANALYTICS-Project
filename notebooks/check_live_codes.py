import requests

searches = [
    "SBI Large Cap",
    "SBI Bluechip Fund",
    "HDFC Large Cap",
    "HDFC Top 100",
    "ICICI Prudential Large Cap",
    "Nippon India Large Cap",
    "Axis Large Cap",
    "Axis Bluechip Fund"
]

for name in searches:
    response = requests.get(
        "https://api.mfapi.in/mf/search",
        params={"q": name},
        timeout=30
    )

    print("\nSEARCH:", name)

    for item in response.json():
        print(
            item.get("schemeCode"),
            "|",
            item.get("schemeName")
        )