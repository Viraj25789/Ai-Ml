# Deployment guide for the Ai-Ml repository

This repository contains independent projects, not one combined web application. Deploy each app from its own folder and use its own dependency file.

## Live-demo options

| Project | Suggested hosting | Entry file | Deployment notes |
|---|---|---|---|
| RetailIQ v4 | [Live demo](https://3n8ydxzcetya44d2igw85x.streamlit.app/) · [Streamlit Community Cloud](https://share.streamlit.io/) | `Data-Analytics/RetailIQ/retailiq_4/app.py` | Generates its synthetic SQLite database when missing. Groq is optional; add `GROQ_API_KEY` as a secret only if enabling the optional LLM fallback. |
| VidBrain | [Live demo](https://hhq5vnpgvfnttshni3fgrl.streamlit.app/) · [Streamlit Community Cloud](https://share.streamlit.io/) | `AI-Projects/VidBrain/app.py` | Requires `GROQ_API_KEY` in Streamlit Secrets. Videos must have accessible transcripts. |
| Ford Car Price Prediction | [Streamlit Community Cloud](https://share.streamlit.io/) | `Machine-Learning/Car Price Prediction/app.py` | Uses the repository-root `requirements.txt`; trains the existing Ford regression pipeline on first startup if no model artifact exists. No secrets required. Educational estimate only. |
| Heart Disease Prediction | [Live demo](https://hpgamp6ntx2a3erhvh9gqc.streamlit.app/) · [Streamlit Community Cloud](https://share.streamlit.io/) | `Machine-Learning/Heart_Disease_Prediction/app.py` | Uses the repository-root `requirements.txt`; trains the model from the included dataset when the model file is missing. Educational demonstration only, not for medical decisions. |
| Crypto Market Pipeline | [Scheduled GitHub Actions](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019452342) | `.github/workflows/crypto-market-pipeline-scheduled.yml` | Daily workflow; outputs are downloadable run artifacts, not a live dashboard. |
| Book Price Intelligence | [Scheduled GitHub Actions](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019445461) | `.github/workflows/book-price-intelligence-scheduled.yml` | Daily workflow; outputs are downloadable run artifacts. Scraping remains subject to target-site rules and availability. |
| Other ML/data experiments | Run locally | Each project README | Some are notebooks, scripts or experiments rather than hosted web applications. |

## Streamlit Community Cloud setup

For each Streamlit app:

1. Push the repository to GitHub.
2. Open Streamlit Community Cloud and sign in with GitHub.
3. Create a new app and select `Viraj25789/Ai-Ml` and branch `main`.
4. Enter the exact entry-file path from the table above.
5. Deploy the app.
6. For Heart Disease Prediction and Ford Car Price Prediction, use the repository-root `requirements.txt`. Do not enter a custom dependency path containing the old folder name.
7. Add required API keys under the app's Secrets settings. Neither Heart Disease Prediction nor Ford Car Price Prediction requires secrets. Never commit `.streamlit/secrets.toml` or real API keys.
8. Open the deployed app and test the main user flow before sharing its URL.

## Local development

For local setup, open the individual project README. Each project has its own dependencies and may need its own data-generation or model-training step. Do not install one combined requirements file for the entire repository.

## Live-demo policy

A deployment configuration or a successful build is not proof that the public application works. Add a public demo link to a project README only after opening the URL and checking the main features. Never publish credentials, private data or user information.
