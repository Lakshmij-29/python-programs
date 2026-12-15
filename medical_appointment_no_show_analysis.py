import pandas as pd

data = pd.read_csv("appointments.csv")
data["Appointment_Date"] = pd.to_datetime(data["Appointment_Date"])
data["Day"] = data["Appointment_Date"].dt.day_name()
report = data.groupby("Day")["No_Show"].mean().mul(100)
print("No-show percentage by weekday:")
print(report.round(2))
report.to_csv("appointment_no_show_report.csv")
