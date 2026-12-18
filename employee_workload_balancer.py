import pandas as pd

data = pd.read_csv("employee_tasks.csv")
workload = data.groupby("Employee_ID")["Task_Hours"].sum()
average = workload.mean()
for employee, hours in workload.items():
    status = "Overloaded" if hours > average * 1.2 else "Balanced"
    print(employee, hours, status)
