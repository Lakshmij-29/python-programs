import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url, timeout=10)
response.raise_for_status()
users = response.json()
data = pd.DataFrame(users)
data = data[["id", "name", "username", "email", "phone"]]
data.to_csv("collected_user_data.csv", index=False)
print("Records collected:", len(data))
