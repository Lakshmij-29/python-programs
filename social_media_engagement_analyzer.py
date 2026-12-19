import pandas as pd

data = pd.read_csv("social_media_posts.csv")
data["Engagement"] = data["Likes"] + data["Comments"] + data["Shares"]
data["Engagement_Rate"] = data["Engagement"] / data["Reach"].replace(0, pd.NA) * 100
ranking = data.sort_values("Engagement_Rate", ascending=False)
print(ranking[["Post_ID", "Engagement_Rate"]].head(10))
ranking.to_csv("engagement_report.csv", index=False)
