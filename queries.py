import sqlite3
import pandas as pd

conn = sqlite3.connect("health.db")

query = """
SELECT a.country_name,
       a.life_expectancy AS y2000,
       b.life_expectancy AS y2020,
       ROUND(b.life_expectancy - a.life_expectancy, 1) AS gain
FROM life_expectancy a
JOIN life_expectancy b ON a.country_code = b.country_code
WHERE a.year = 2000 AND b.year = 2020
ORDER BY gain DESC
LIMIT 10
"""

print(pd.read_sql(query, conn))