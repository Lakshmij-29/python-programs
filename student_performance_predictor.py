
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

data = pd.read_csv("student_records.csv").dropna()
X = data[["Attendance", "Study_Hours", "Previous_Score"]]
y = data["Final_Score"]
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)
student = pd.DataFrame([[85, 4, 78]], columns=X.columns)
score = model.predict(student)[0]
print("Predicted academic score:", round(score, 2))
