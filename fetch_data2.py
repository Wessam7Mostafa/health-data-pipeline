import requests
import pandas as pd

url = "https://api.worldbank.org/v2/country/all/indicator/SP.DYN.LE00.IN"
params = {"format": "json", "date": "2000:2024", "per_page": 20000}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()
records = response.json()[1]

df = pd.DataFrame(
    {
        "country_code": [r["countryiso3code"] for r in records],
        "country_name": [r["country"]["value"] for r in records],
        "year": [int(r["date"]) for r in records],
        "life_expectancy": [r["value"] for r in records],
    }
)

print(df.head())
print("Rows:", len(df))
df.to_csv("life_expectancy_raw.csv", index=False)