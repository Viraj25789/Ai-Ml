# Book Price Intelligence Pipeline

An end-to-end Python data analytics project that collects book catalog data, cleans and validates records, stores them in SQLite, and generates business insights using Pandas and SQL.

## Project Overview

1. Extract book information from Books to Scrape.
2. Clean prices, ratings, titles, and stock information.
3. Validate records and remove invalid data.
4. Store the latest catalog in SQLite.
5. Analyze prices, ratings, and stock availability.
6. Generate an executive summary report.
7. Explore the latest catalog through an optional Streamlit dashboard.

## Architecture

```text
Books to Scrape Website
         |
         v
    scraper.py
         |
         v
  data/raw_books.csv
         |
         v
    cleaner.py
         |
         +------> data/clean_books.csv
         |
         v
    database.py
         |
         v
   SQLite Database
         |
         v
    analysis.py
         |
         +------> Business Insights
         |
         +------> Streamlit Dashboard (app.py)
```

## Tech Stack

Python, Requests, BeautifulSoup, Pandas, SQLite, SQL, Pytest and Streamlit.

## Run the original pipeline

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the existing workflow in order:

```bash
python scraper.py
python cleaner.py
python analysis.py
```

Run tests:

```bash
pytest -v
```

## Run the interactive dashboard

The dashboard reuses the existing scraper, cleaner, database and analysis modules. It supports collecting a selected number of catalog pages, summary metrics, inventory analysis, rating-based price summaries, catalog filters and CSV export.

For local setup, install the dashboard dependencies:

```bash
pip install -r ../../BookPriceIntelligence/requirements.txt
```

Then run the dashboard from this directory:

```bash
streamlit run app.py
```

For Streamlit Community Cloud, use this deployment entry point:

```text
Data-Analytics/BookPriceIntelligence/app.py
```

## Data source and limitations

[Books to Scrape](https://books.toscrape.com/) is a demonstration bookstore intended for practicing web scraping. Prices are displayed in GBP. The dashboard shows the latest collected snapshot, not guaranteed real-time commercial retail prices.

## Project structure

```text
version_4/
├── data/
├── scraper.py
├── cleaner.py
├── database.py
├── analysis.py
├── app.py
├── test_pipeline.py
├── test_scraper.py
└── requirements.txt
```

## Author

**Viraj Parmar**

GitHub: [Viraj25789](https://github.com/Viraj25789)
