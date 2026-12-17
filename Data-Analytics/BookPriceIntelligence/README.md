# Book Price Intelligence — Streamlit Dashboard

This folder contains the deployment entry point for the interactive dashboard. The original Version 4 ETL pipeline remains in **[Book Price Intelligence/version_4](../Book%20Price%20Intelligence/version_4/)** and is reused by the app.

## Deploy on Streamlit Community Cloud

- Repository: `Viraj25789/Ai-Ml`
- Branch: `main`
- Main file path: `Data-Analytics/BookPriceIntelligence/app.py`

Streamlit installs dependencies from this folder's `requirements.txt`.

## Run locally

From this folder:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard collects the selected number of pages from Books to Scrape, runs the existing cleaning and SQLite pipeline, and displays catalog metrics, inventory analysis, price-by-rating summaries, filters, and a CSV download.

The deployed app uses an ephemeral filesystem. A catalog snapshot collected on the hosted app may be reset when its environment restarts. Collect fresh data after a restart if needed.

This is an educational demo using Books to Scrape, not a production retail price-monitoring service.
