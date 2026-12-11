import pandas as pd

data = pd.read_csv("customer_orders.csv")
data["Order_Date"] = pd.to_datetime(data["Order_Date"])
data["Cohort"] = data.groupby("Customer_ID")["Order_Date"].transform("min").dt.to_period("M")
data["Order_Month"] = data["Order_Date"].dt.to_period("M")
data["Months_Active"] = (data["Order_Month"].dt.year - data["Cohort"].dt.year) * 12 + data["Order_Month"].dt.month - data["Cohort"].dt.month
cohorts = data.pivot_table(index="Cohort", columns="Months_Active", values="Customer_ID", aggfunc="nunique")
print(cohorts)
cohorts.to_csv("customer_cohort_report.csv")
