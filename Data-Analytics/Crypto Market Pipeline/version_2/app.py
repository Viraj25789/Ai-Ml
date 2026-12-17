"""Streamlit dashboard for the Crypto Market Data Pipeline."""

import logging
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from api_analyzer import MarketAnalyzer
from api_pipeline import CoinGeckoPipeline
from database import CryptoDatabase

DATA_DIR = PROJECT_DIR / "data"
DB_PATH = DATA_DIR / "crypto_market.db"
CSV_PATH = DATA_DIR / "latest_market_data.csv"

logging.basicConfig(level=logging.INFO)

st.set_page_config(
    page_title="Crypto Market Intelligence",
    page_icon="₿",
    layout="wide",
)

st.title("Crypto Market Intelligence")
st.caption(
    "A descriptive market-data dashboard using CoinGecko's public API. "
    "USD prices · Latest collected snapshot"
)

with st.sidebar:
    st.header("Market data")
    st.caption("Collects the top 50 assets by market capitalization.")
    refresh = st.button(
        "Fetch latest market snapshot",
        type="primary",
        use_container_width=True,
    )
    st.caption("API availability and rate limits are controlled by CoinGecko.")
    st.divider()
    st.caption("This dashboard is for data engineering and learning, not trading advice.")

if refresh:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    pipeline = CoinGeckoPipeline(
        db=CryptoDatabase(str(DB_PATH)),
        output_path=str(CSV_PATH),
    )
    try:
        with st.spinner("Fetching, validating and saving market data..."):
            success = pipeline.run()
        if success:
            st.success("Latest market snapshot saved successfully.")
        else:
            st.error(
                "The API request or data-storage step did not complete. "
                "Your previously saved database snapshot has been retained."
            )
    except Exception as exc:
        logging.exception("Market refresh failed")
        st.error(f"Market refresh failed: {exc}")
    finally:
        pipeline.close()

if not DB_PATH.exists():
    st.info("No saved market snapshot yet. Select **Fetch latest market snapshot** in the sidebar.")
    st.markdown(
        "**Pipeline:** CoinGecko API → validation and transformation → SQLite history "
        "and CSV backup → market analysis."
    )
    st.stop()

db = CryptoDatabase(str(DB_PATH))
analyzer = MarketAnalyzer(db=db)
report = analyzer.generate_report()

if report is None:
    st.info("The database has no valid market snapshot. Fetch market data to get started.")
    st.stop()

latest_query = """
    SELECT asset_name, symbol, current_price, market_cap,
           price_change_24h, roi_percentage, extracted_at
    FROM market_data
    WHERE extracted_at = (SELECT MAX(extracted_at) FROM market_data)
    ORDER BY market_cap DESC
"""
latest = db.execute_query(latest_query)

if latest is None or latest.empty:
    st.error("Could not read the latest saved market snapshot.")
    st.stop()

gainer = report["top_gainer"]
loser = report["top_loser"]

st.subheader("Latest snapshot")
st.caption(f"Collected at: {report['data_timestamp']}")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Assets analyzed", f"{report['total_assets']:,}")
c2.metric("Average 24h change", f"{report['average_change']:+.2f}%")
c3.metric("Top gainer", gainer["symbol"].upper(), f"{gainer['change']:+.2f}%")
c4.metric("Top loser", loser["symbol"].upper(), f"{loser['change']:+.2f}%")

st.subheader("Market movement")
chart_data = latest[["asset_name", "price_change_24h"]].copy()
chart_data = chart_data.sort_values("price_change_24h", ascending=False)
chart_data = chart_data.set_index("asset_name")
st.bar_chart(chart_data, y="price_change_24h")

left, right = st.columns(2)
with left:
    st.markdown("**Top gainers**")
    st.dataframe(
        latest.nlargest(10, "price_change_24h")[
            ["asset_name", "symbol", "current_price", "price_change_24h"]
        ],
        use_container_width=True,
        hide_index=True,
    )
with right:
    st.markdown("**Top losers**")
    st.dataframe(
        latest.nsmallest(10, "price_change_24h")[
            ["asset_name", "symbol", "current_price", "price_change_24h"]
        ],
        use_container_width=True,
        hide_index=True,
    )

st.subheader("Explore assets")
search = st.text_input("Search by asset name or symbol")
min_change, max_change = float(latest["price_change_24h"].min()), float(latest["price_change_24h"].max())
change_range = st.slider(
    "24-hour change range (%)",
    min_value=min_change,
    max_value=max_change if max_change > min_change else min_change + 0.01,
    value=(min_change, max_change if max_change > min_change else min_change + 0.01),
)
filtered = latest[
    latest["price_change_24h"].between(change_range[0], change_range[1])
].copy()
if search.strip():
    term = search.strip().lower()
    filtered = filtered[
        filtered["asset_name"].str.lower().str.contains(term, na=False)
        | filtered["symbol"].str.lower().str.contains(term, na=False)
    ]

display = filtered.rename(
    columns={
        "asset_name": "Asset",
        "symbol": "Symbol",
        "current_price": "Price (USD)",
        "market_cap": "Market cap (USD)",
        "price_change_24h": "24h change (%)",
        "roi_percentage": "ROI (%)",
        "extracted_at": "Snapshot time",
    }
)
st.caption(f"{len(display):,} matching assets")
st.dataframe(display, use_container_width=True, hide_index=True)

if CSV_PATH.exists():
    st.download_button(
        "Download latest snapshot (CSV)",
        data=CSV_PATH.read_bytes(),
        file_name="crypto_market_snapshot.csv",
        mime="text/csv",
    )

with st.expander("Historical snapshot information"):
    history = db.execute_query(
        """
        SELECT extracted_at, COUNT(*) AS asset_count,
               AVG(price_change_24h) AS average_24h_change
        FROM market_data
        GROUP BY extracted_at
        ORDER BY extracted_at DESC
        LIMIT 20
        """
    )
    if history is not None and not history.empty:
        st.dataframe(history, use_container_width=True, hide_index=True)
    else:
        st.write("No historical snapshots are available yet.")

with st.expander("About the data and limitations"):
    st.write(
        "The dashboard displays descriptive information returned by CoinGecko. "
        "The average 24-hour change is a simple arithmetic mean across the collected "
        "assets, not a market-cap-weighted index. Snapshots are recorded only when "
        "the refresh button is used. Streamlit Community Cloud uses temporary local "
        "storage, so its SQLite history and CSV may reset when the app restarts. "
        "Market data can be delayed, incomplete, or unavailable due to API limits."
    )
