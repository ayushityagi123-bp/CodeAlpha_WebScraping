
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

# Step 1: Website URL
url = "https://books.toscrape.com/"

try:
    print("Connecting to website...")

    # Step 2: Send request
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    print("Website connected successfully!")

    # Step 3: Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 4: Find all books
    books = soup.find_all("article", class_="product_pod")

    book_data = []

    # Step 5: Extract book details
    for book in books:

        title = book.find("h3").find("a").get("title")

        price = book.find(
            "p", class_="price_color"
        ).text

        rating = book.find(
            "p", class_="star-rating"
        ).get("class")[1]

        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        relative_url = book.find(
            "h3"
        ).find("a").get("href")

        product_url = urljoin(url, relative_url)

        book_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Product URL": product_url
        })

    print("Total books scraped:", len(book_data))

    # Step 6: Convert data into DataFrame
    df = pd.DataFrame(book_data)

    # Step 7: Clean price column
    df["Price"] = (
        df["Price"]
        .str.replace("Â", "", regex=False)
        .str.replace("£", "", regex=False)
        .str.strip()
        .astype(float)
    )

    # Step 8: Check dataset
    print("\nFirst 5 Books:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns)

    print("\nDataset Information:")
    df.info()

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nCleaned Prices:")
    print(df["Price"].head())

    # Step 9: Save cleaned CSV
    Path("output").mkdir(exist_ok=True)

    df.to_csv(
        "output/books.csv",
        index=False,
        encoding="utf-8"
    )

    print("\nCSV file saved successfully!")
    print("File location: output/books.csv")

except requests.exceptions.RequestException as e:
    print("Website connection error:", e)

except Exception as e:
    print("An error occurred:", e)
