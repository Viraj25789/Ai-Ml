"""Interactive dashboard for the Book Price Intelligence pipeline."""

from pathlib import Path
import logging
import sys

import pandas as pd
import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from scraper import ECommerceScraper
from cleaner import DataCleaner
from analysis import CatalogAnalyzer

DATA_DIR = PROJECT_DIR / "data"
RAW_CSV = DATA_DIR / "raw_books.csv"
CLEAN_CSV = DATA_DIR / "clean_books.csv"
DB_FILE = DATA_DIR / "ecommerce_catalog.db"
SOURCE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

logging.basicConfig(level=logging.INFO)

st.set_page_config(
    page_title="Book Price Intelligence",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Book Price Intelligence")
st.caption(
    "A practical e-commerce analytics dashboard powered by a live demo bookstore catalog."
)

with st.sidebar:
    st.header("Data collection")
    pages = st.slider(
        "Catalog pages to collect",
        min_value=1,
        max_value=50,
        value=5,
        help="Books to Scrape is a demo website with 50 catalog pages.",
    )
    st.caption("Each page contains up to 20 book listings.")
    collect_clicked = st.button(
        "Collect and refresh catalog",
        type="primary",
        use_container_width=True,
    )
    st.divider()
    st.caption("Source: Books to Scrape")
    st.caption("Currency: GBP (£)")

if collect_clicked:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with st.spinner(f"Collecting {pages} catalog page(s), cleaning records and updating SQLite..."):
        scraper = ECommerceScraper(
            base_url=SOURCE_URL,
            output_path=str(RAW_CSV),
            request_delay=0.25,
        )
        scraped = scraper.run(num_pages=pages)
        if not scraped:
            st.error(
                "Collection did not complete. Existing valid data has been preserved. "
                "Please try again later."
            )
        else:
            cleaner = DataCleaner(
                raw_data_path=str(RAW_CSV),
                clean_data_path=str(CLEAN_CSV),
                db_path=str(DB_FILE),
            )
            cleaned = cleaner.process_and_save()
            if cleaned is None or cleaned.empty:
                st.error("The collected data could not be cleaned and stored.")
            else:
                st.session_state["last_collection_count"] = len(cleaned)
                st.success(f"Catalog refreshed successfully: {len(cleaned)} valid books.")

if DB_FILE.exists():
    analyzer = CatalogAnalyzer(db_path=str(DB_FILE))
    catalog = analyzer.load_catalog_data()
else:
    catalog = pd.DataFrame()

if catalog.empty:
    st.info(
        "No catalog snapshot is available yet. Use **Collect and refresh catalog** "
        "in the sidebar to fetch the demo bookstore data."
    )
    st.markdown(
        "**What this project demonstrates:** web scraping, data validation, "
        "ETL processing, SQLite storage, and business analytics."
    )
    st.stop()

metrics = analyzer.compute_summary_statistics(catalog)
extremes = analyzer.find_price_extremes(catalog)
correlation = analyzer.compute_correlation(catalog)
rating_summary = analyzer.analyze_price_by_rating(catalog)

st.subheader("Catalog overview")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Books analyzed", f"{metrics['total_records']:,}")
m2.metric("Average price", f"£{metrics['mean_price']:.2f}")
m3.metric("Median price", f"£{metrics['median_price']:.2f}")
m4.metric("In-stock rate", f"{metrics['in_stock_rate_pct']:.1f}%")

left, right = st.columns(2)
with left:
    st.subheader("Inventory status")
    inventory = pd.DataFrame(
        {
            "Status": ["In stock", "Out of stock"],
            "Books": [
                metrics["in_stock_count"],
                metrics["out_of_stock_count"],
            ],
        }
    ).set_index("Status")
    st.bar_chart(inventory)

with right:
    st.subheader("Average price by rating")
    if not rating_summary.empty:
        price_chart = rating_summary.set_index("rating")[["average_price"]]
        st.bar_chart(price_chart)
    else:
        st.info("Not enough rating data for this chart.")

st.subheader("Price extremes")
cheap, costly = st.columns(2)
with cheap:
    st.metric("Cheapest book", f"£{extremes['cheapest_price']:.2f}")
    st.write(extremes["cheapest_title"])
with costly:
    st.metric("Most expensive book", f"£{extremes['most_expensive_price']:.2f}")
    st.write(extremes["most_expensive_title"])

st.subheader("Price and rating analysis")
if correlation is None:
    st.write("Correlation is unavailable because there is not enough variation in the data.")
else:
    st.metric("Pearson correlation", f"{correlation:.3f}")
    st.caption(
        "This measures linear association only; it does not show that price causes a rating."
    )

st.subheader("Rating breakdown")
if not rating_summary.empty:
    display_summary = rating_summary.rename(
        columns={
            "rating": "Rating (1–5)",
            "item_count": "Book count",
            "average_price": "Average price (£)",
            "min_price": "Minimum price (£)",
            "max_price": "Maximum price (£)",
        }
    )
    st.dataframe(display_summary, use_container_width=True, hide_index=True)

st.subheader("Catalog explorer")
filter_col1, filter_col2 = st.columns(2)
with filter_col1:
    stock_filter = st.selectbox(
        "Availability",
        ["All", "In stock", "Out of stock"],
    )
with filter_col2:
    rating_filter = st.selectbox(
        "Minimum rating",
        [1, 2, 3, 4, 5],
        index=0,
    )

filtered = catalog.copy()
if stock_filter == "In stock":
    filtered = filtered[filtered["in_stock"].astype(bool)]
elif stock_filter == "Out of stock":
    filtered = filtered[~filtered["in_stock"].astype(bool)]
filtered = filtered[filtered["rating"] >= rating_filter]
filtered = filtered.rename(
    columns={
        "title": "Book title",
        "price_gbp": "Price (£)",
        "rating": "Rating",
        "in_stock": "In stock",
    }
)
st.caption(f"Showing {len(filtered):,} matching books.")
st.dataframe(filtered, use_container_width=True, hide_index=True)

if CLEAN_CSV.exists():
    st.download_button(
        "Download cleaned catalog (CSV)",
        data=CLEAN_CSV.read_bytes(),
        file_name="book_catalog_clean.csv",
        mime="text/csv",
    )

with st.expander("About this project and its limitations"):
    st.write(
        "This is an educational analytics project using Books to Scrape, a demo "
        "e-commerce website. Prices are shown in GBP as published by the source. "
        "The dashboard reports the latest collected snapshot; it is not a live "
        "retail price tracker and does not provide purchasing or investment advice."
    )
