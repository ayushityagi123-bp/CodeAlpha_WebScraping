
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

book_data = []

# Scrape 5 pages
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

# Convert into DataFrame
df = pd.DataFrame(book_data)

# Clean Price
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
print("CSV Saved Successfully!")
print(df.head())
