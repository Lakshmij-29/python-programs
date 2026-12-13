import pandas as pd

data = pd.read_csv("energy_consumption.csv")
data["Timestamp"] = pd.to_datetime(data["Timestamp"])
data["Hour"] = data["Timestamp"].dt.hour
hourly = data.groupby("Hour")["Energy_kWh"].mean()
peak_hour = hourly.idxmax()
print("Average hourly consumption:")
print(hourly.round(2))
print("Peak consumption hour:", peak_hour)
