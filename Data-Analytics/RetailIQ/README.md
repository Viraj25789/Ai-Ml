# RetailIQ — Project Overview

RetailIQ is a retail analytics application developed in numbered stages. The numbered folders are intentional: they preserve the development journey instead of hiding earlier work behind one rewritten "final" project.

## Follow the development journey

| Version | Focus | What changed |
|---|---|---|
| [Version 1](./retailiq_1/) | First working analytics application | Dashboard, SQL practice library, TF-IDF query retrieval, RFM customer segmentation with KMeans, and SQL playground. |
| [Version 2](./retailiq_2/) | Natural-language SQL extension | Added an optional Groq LLM fallback when the saved query library does not find a suitable report, with SQL validation and read-only query execution documented in the version. |
| [Version 3](./retailiq_3/) | Interface design experiment | Added a separate theme module with a defined colour palette, typography, reusable layout helpers and chart styling. |
| [Version 4](./retailiq_4/) | Testing and portfolio-ready baseline | Added automated tests, a GitHub Actions workflow, clearer setup documentation and checks for saved queries, database integrity and unsafe SQL. |

Each version folder remains available so a reviewer can compare the implementation stages. The versions are historical snapshots, not four separate products.

## Recommended starting point

Start with [RetailIQ Version 4](./retailiq_4/README.md) for the most recent documented application and setup instructions.

- [Version 4 source code](./retailiq_4/)
- [Version 4 automated tests](./retailiq_4/tests/)
- [Version 4 GitHub Actions workflow](./retailiq_4/.github/workflows/retailiq-tests.yml)
- [Version history and learning notes](./VERSION_HISTORY.md)

## What the project demonstrates

- Python application development with Streamlit
- SQL querying, joins, grouping and business reporting
- Relational database use with SQLite
- Data analysis with Pandas and NumPy
- TF-IDF text retrieval for matching business questions to saved SQL reports
- Optional LLM-assisted SQL generation in later versions
- RFM analysis and KMeans clustering
- SQL validation, read-only execution and automated tests

## Dataset

The application uses generated sample retail data. It is synthetic and does not represent real business transactions.

## Run Version 4

From the repository root:

```bash
cd Data-Analytics/RetailIQ/retailiq_4
python -m venv .venv
```

Windows activation:

```bash
.venv\\Scripts\\activate
```

Install and run:

```bash
python -m pip install -r requirements.txt
python seed_data.py
streamlit run app.py
```

Run tests:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

See the Version 4 README for optional Groq configuration and deployment details.

## Development approach

The version folders are deliberately retained as a learning and development record. Improvements should be made in the current working version unless a change is specifically intended to document an earlier stage. Do not delete or overwrite earlier versions just to make the repository look smaller.
