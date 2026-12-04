
# E-commerce Product Data Scraper & Analyzer

## Project Overview
A Python-based web scraping and data analysis project that extracts book information from Books to Scrape.

## Features
- Scrapes product data from 5 pages.
- Collects approximately 100 book records.
- Extracts title, price, rating, availability, and product URL.
- Cleans and analyzes data using Pandas.
- Generates data visualizations using Matplotlib.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- Git & GitHub

## Project Structure
```text
CodeAlpha_WebScraping/
│
├── main.py
├── visualization.py
├── PROJECT_REPORT.md
├── README.md
├── requirements.txt
│
└── output/
    ├── books.csv
    ├── price_distribution.png
    ├── rating_distribution.png
    └── price_vs_rating.png
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scraper:

```bash
python main.py
```

Generate visualizations:

```bash
python visualization.py
```

## Dataset
Source: https://books.toscrape.com/

## Learning Outcomes
- Web scraping
- Data extraction
- Data cleaning
- Exploratory data analysis
- Data visualization

## Author
Ayushi Tyagi
