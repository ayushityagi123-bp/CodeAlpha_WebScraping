
import requests
from pathlib import Path

url = "https://books.toscrape.com/"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    print("Website connected successfully!")
    print("Status Code:", response.status_code)

    # Create data folder
    Path("data").mkdir(exist_ok=True)

    # Save HTML content
    Path("data/page1.html").write_text(
        response.text,
        encoding="utf-8"
    )

    print("HTML file saved successfully!")

except requests.exceptions.RequestException as e:
    print("Error:", e)
