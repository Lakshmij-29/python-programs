import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("support_tickets.csv").dropna()
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(data["Ticket"])
model = MultinomialNB()
model.fit(X, data["Department"])
ticket = input("Enter customer issue: ")
prediction = model.predict(vectorizer.transform([ticket]))
print("Route ticket to:", prediction[0])
