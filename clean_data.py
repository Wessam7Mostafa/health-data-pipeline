import pandas as pd

df = pd.read_csv("life_expectancy_raw.csv")
print("Before:", len(df))

df = df.dropna(subset=["life_expectancy"])
df = df.drop_duplicates()
df["life_expectancy"] = df["life_expectancy"].round(1)
df = df.sort_values(["country_name", "year"])

print("After:", len(df))
print(df.head())
df.to_csv("life_expectancy_clean.csv", index=False)