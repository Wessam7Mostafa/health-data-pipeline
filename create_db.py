import pandas as pd

df = pd.read_csv("life_expectancy_clean.csv")
import requests

r = requests.get("https://api.worldbank.org/v2/country?format=json&per_page=400")
meta = r.json()[1]
real = {c["id"] for c in meta if c["region"]["value"] != "Aggregates"}

before = len(df)
df = df[df["country_code"].isin(real)]
print(before, len(df))
print(df["country_code"].nunique())
import sqlite3

print("duplicates:", df.duplicated(["country_code", "year"]).sum())

conn = sqlite3.connect("health.db")
df.to_sql("life_expectancy", conn, if_exists="replace", index=False)
conn.close()
print("saved")