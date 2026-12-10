import pandas as pd
from sklearn.ensemble import IsolationForest

data = pd.read_csv("transactions.csv")
features = data[["Amount", "Transaction_Count", "Account_Age_Days"]].dropna()
model = IsolationForest(contamination=0.03, random_state=42)
data.loc[features.index, "Risk_Flag"] = model.fit_predict(features)
data["Risk_Flag"] = data["Risk_Flag"].map({1: "Normal", -1: "Review"})
print(data[data["Risk_Flag"] == "Review"])
data.to_csv("transaction_risk_report.csv", index=False)
