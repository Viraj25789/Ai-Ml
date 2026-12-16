# RetailIQ — Version History

This document explains why the numbered folders exist and what each stage represents. It is intended to help a reviewer understand the project's progression and help the author explain the development decisions in an interview.

## Version 1 — Core analytics application

**Main goal:** Turn SQL practice into a usable retail analytics application.

Implemented capabilities visible in this version:
- Streamlit dashboard with retail KPIs and charts.
- A library of 60 prepared SQL questions.
- TF-IDF and cosine-similarity retrieval to find a matching saved query from a natural-language question.
- RFM customer analysis and KMeans clustering.
- SQL playground for read queries.

**Learning demonstrated:** SQL filtering, aggregation, joins, query organization, basic text retrieval, data visualization and introductory clustering.

## Version 2 — Optional LLM SQL fallback

**Main goal:** Support questions that do not match the prepared SQL library.

This version adds an optional Groq-based SQL generation module. The documented flow checks the saved query library first and uses the LLM only as a fallback. SQL validation and read-only SQLite execution are included as safeguards.

**Learning demonstrated:** External API calls, environment-based secrets, fallback logic, SQL validation and the trade-offs between fixed reports and generated queries.

## Version 3 — Visual design experiment

**Main goal:** Give the application a more consistent visual identity.

This version includes a separate theme module defining colours, typography, reusable page elements and Plotly chart styling.

**Learning demonstrated:** Separating presentation helpers from application logic and building a small reusable design system.

Note: this is recorded as a version-stage design experiment. Check the actual files in each numbered folder when comparing which styling code is present in a particular version.

## Version 4 — Testing and documented baseline

**Main goal:** Make the application easier to verify, run and review.

The version includes:
- A dedicated unittest test suite.
- A GitHub Actions workflow that runs tests on pushes and pull requests.
- Checks that the 60 saved SQL queries are present, pass safety validation and execute.
- Database record-count and relationship-integrity checks.
- Tests that unsafe SQL is rejected and SQL model output is cleaned.
- A test that protects an existing database from accidental overwrite.
- Setup, configuration and deployment notes in the README.

**Learning demonstrated:** Automated testing, test isolation with a temporary database, CI workflows, data integrity checks and safer project documentation.

## How to explain the version approach in an interview

"I kept numbered versions because I wanted the repository to show how the project developed. Version 1 started as a retail dashboard built around SQL practice. Version 2 extended question answering with an optional LLM fallback while keeping saved queries as the first choice. Version 3 explored a reusable visual theme. Version 4 focused on tests, database integrity and CI so the project could be checked more reliably. I kept the earlier versions so the development decisions remain visible."

Only describe features you have personally run and can explain. The version folders are evidence of the code stages; they do not by themselves prove that every deployment was live or every feature was used by real customers.
