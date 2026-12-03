
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

book_data = []

# Visit 5 pages
for page in range(1, 6):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    print(f"Scraping Page {page}...")

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.find("h3").find("a").get("title")
            price = book.find("p", class_="price_color").text
            rating = book.find("p", class_="star-rating").get("class")[1]
            availability = book.find(
                "p", class_="instock availability"
            ).text.strip()

            relative_url = book.find("h3").find("a").get("href")
            product_url = urljoin(url, relative_url)

            book_data.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
                "Product URL": product_url
            })

    except requests.exceptions.RequestException as e:
        print(f"Error on Page {page}: {e}")

# Convert data into DataFrame
df = pd.DataFrame(book_data)

# Clean price
df["Price"] = (
    df["Price"]
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.strip()
    .astype(float)
)

# Save CSV
Path("output").mkdir(exist_ok=True)
df.to_csv("output/books.csv", index=False, encoding="utf-8")

print("\nTotal Books Scraped:", len(df))
print("Dataset Shape:", df.shape)
print("\nFirst 5 Books:")
print(df.head())
print("\nCSV Saved Successfully!")
print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nRating Distribution:")
print(df["Rating"].value_counts())
print("\n========== BASIC DATA ANALYSIS ==========")

# Average book price
print("Average Price:", df["Price"].mean())

# Most expensive book
print("Maximum Price:", df["Price"].max())

# Cheapest book
print("Minimum Price:", df["Price"].min())

# Average rating
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating_Number"] = df["Rating"].map(rating_map)

print("Average Rating:", df["Rating_Number"].mean())

# Highest rated books
print("\n5-Star Books:")
print(df[df["Rating"] == "Five"][["Title", "Price", "Rating"]])

# Lowest priced books
print("\nTop 5 Cheapest Books:")
print(df.nsmallest(5, "Price")[["Title", "Price"]])

import matplotlib.pyplot as plt

# Price Distribution Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Price"], bins=10, edgecolor="black")

plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("output/price_distribution.png")
plt.show()