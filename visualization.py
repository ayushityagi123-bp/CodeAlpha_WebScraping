
import pandas as pd
import matplotlib.pyplot as plt

# Load existing dataset
df = pd.read_csv("output/books.csv")

print("Dataset Loaded Successfully!")
print("Total Books:", len(df))

# Convert ratings into numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating_Number"] = df["Rating"].map(rating_map)

# Price Distribution Chart
plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=10, edgecolor="black")
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("output/price_distribution.png")
plt.show()

# Rating Distribution Chart
rating_counts = df["Rating"].value_counts()
rating_order = ["One", "Two", "Three", "Four", "Five"]
rating_counts = rating_counts.reindex(rating_order, fill_value=0)

plt.figure(figsize=(8, 5))
plt.bar(rating_counts.index, rating_counts.values)
plt.title("Book Rating Distribution")
plt.xlabel("Book Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("output/rating_distribution.png")
plt.show()

# Price vs Rating Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(df["Rating_Number"], df["Price"])
plt.title("Book Price vs Rating")
plt.xlabel("Book Rating")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("output/price_vs_rating.png")
plt.show()

print("All Charts Generated Successfully!")
print("\n===== BUSINESS INSIGHTS =====")

print("Total Books:", len(df))
print("Average Price:", round(df["Price"].mean(), 2))
print("Highest Price:", round(df["Price"].max(), 2))
print("Lowest Price:", round(df["Price"].min(), 2))

print("\nMost Common Rating:")
print(df["Rating"].value_counts().idxmax())

print("\nMost Expensive Book:")
print(df.loc[df["Price"].idxmax(), "Title"])

print("\nCheapest Book:")
print(df.loc[df["Price"].idxmin(), "Title"])
