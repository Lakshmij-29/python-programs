import requests
import pandas as pd
from datetime import datetime

city = "Bengaluru"
url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 12.97, "longitude": 77.59, "current": "temperature_2m,relative_humidity_2m"}
response = requests.get(url, params=params, timeout=10)
response.raise_for_status()
weather = response.json()["current"]
record = {"City": city, "Recorded_At": datetime.now().isoformat(), **weather}
pd.DataFrame([record]).to_csv("weather_history.csv", mode="a", index=False, header=not __import__("os").path.exists("weather_history.csv"))
print(record)
