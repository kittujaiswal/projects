import pandas as pd
import numpy as np

df = pd.read_csv(r"/content/zomato.csv")
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
df["rate"] = pd.to_numeric(df["rate"], errors="coerce")


df["avg cost (two people)"] = df["avg cost (two people)"].astype(str)
df["avg cost (two people)"] = df["avg cost (two people)"].str.replace(",", "")
df["avg cost (two people)"] = pd.to_numeric(df["avg cost (two people)"], errors="coerce")

ratings = df["rate"].dropna().to_numpy()
costs = df["avg cost (two people)"].dropna().to_numpy()

print("📊 Ratings Statistics :")
print(" Mean Rating:", round(ratings.mean(), 2))
print(" Median Rating:", round(np.median(ratings), 2))
print()

print("💰 Cost (for two people) Statistics (NumPy):")
print(" Mean Cost:", round(costs.mean(), 2))
print(" Median Cost:", round(np.median(costs), 2))
print()


# Most common restaurant type
type_counts = df["restaurant type"].value_counts()
most_common_type = type_counts.index[0]
print("🍽️ Most common restaurant type:", most_common_type)
print()

# Average cost for two people by area
area_costs = df.groupby("area")["avg cost (two people)"].mean()
area_costs_sorted = area_costs.sort_values(ascending=False).head(5)

print("📍 Top 5 areas by average cost for two people:")
for area, cost in area_costs_sorted.items():
    print(f" {area}: {round(cost, 2)}")
print()

# Top 5 cuisines
cuisine_counts = df["cuisines type"].value_counts().head(5)

print("🥘 Top 5 cuisines:")
for cuisine, count in cuisine_counts.items():
    print(f" {cuisine}: {count}")
print()

# Highest rated restaurant(s)
max_rating = df["rate"].max()
top_restaurants = df[df["rate"] == max_rating]

print("⭐ Restaurant(s) with maximum rating:")
for i, row in top_restaurants.iterrows():
    print(f" {row['restaurant name']} ({row['area']}) - Rating: {row['rate']}")
print()

# Online order availability
online_order_counts = df["online_order"].value_counts()

print("🛵 Online order availability:")
for option, count in online_order_counts.items():
    print(f" {option}: {count}")
