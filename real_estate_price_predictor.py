
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

data = pd.read_csv("house_prices.csv").dropna()
X = data[["Area", "Bedrooms", "Bathrooms", "Age"]]
y = data["Price"]
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)
house = pd.DataFrame([[1500, 3, 2, 5]], columns=X.columns)
price = model.predict(house)[0]
print("Estimated property price:", round(price, 2))
