# Crypto Market Intelligence Dashboard

This folder contains the Streamlit deployment entry point for the Crypto Market Pipeline. The existing Version 2 extraction, validation, SQLite storage and analysis modules are reused without replacing their original workflow.

## Deploy on Streamlit Community Cloud

- Repository: `Viraj25789/Ai-Ml`
- Branch: `main`
- Main file path: `Data-Analytics/CryptoMarketIntelligence/app.py`

## Run locally

From this folder:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard can fetch the top 50 assets by market capitalization, store a timestamped snapshot, show gainers and losers, chart 24-hour price movement, filter assets and download the latest CSV.

## Data and limitations

The project uses CoinGecko's public API. Availability and rate limits are controlled by the provider. The average 24-hour change is an unweighted arithmetic mean. The dashboard is educational and descriptive, not financial or trading advice.

Streamlit Community Cloud has ephemeral local storage. SQLite history and downloaded CSV data may reset when the hosted environment restarts.
