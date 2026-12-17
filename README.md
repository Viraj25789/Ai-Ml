# Python, Data Analytics & AI/ML Portfolio

![RetailIQ CI](https://github.com/Viraj25789/Ai-Ml/actions/workflows/retailiq-ci.yml/badge.svg) ![VidBrain tests](https://github.com/Viraj25789/Ai-Ml/actions/workflows/vidbrain-tests.yml/badge.svg) ![Heart Disease tests](https://github.com/Viraj25789/Ai-Ml/actions/workflows/heart-disease-prediction.yml/badge.svg)

Practical projects demonstrating Python development, data analytics, machine learning, data pipelines, recommendation systems and retrieval-augmented generation (RAG).

## Featured projects

### Data Analytics & Data Engineering

See the [Data Analytics project index](Data-Analytics/README.md).

| Project | What it demonstrates | Technologies |
|---|---|---|
| [RetailIQ — version history and project overview](Data-Analytics/RetailIQ/) · [Live demo](https://3n8ydxzcetya44d2igw85x.streamlit.app/) | Development journey across four versions: retail dashboard, SQL query retrieval, optional LLM SQL, interface design experiment and automated testing | Python, SQL, SQLite, Streamlit, Pandas, Scikit-learn |
| [Crypto Market Pipeline](Data-Analytics/Crypto%20Market%20Pipeline/version_2/) | REST API extraction, validation, historical snapshots and market analysis | Python, Pandas, Requests, SQLite |
| [Book Price Intelligence](Data-Analytics/Book%20Price%20Intelligence/version_4/) | Web scraping, data cleaning, database storage and exploratory analysis | Python, BeautifulSoup, Pandas, SQLite |

### Machine Learning

See the [Machine Learning project index](Machine-Learning/README.md).

| Project | What it demonstrates | Technologies |
|---|---|---|
| [Customer Churn Intelligence](Machine-Learning/Customer%20Churn%20Intelligence/) | Churn analysis and leakage-aware preprocessing/model pipeline | Python, Pandas, Scikit-learn |
| [Customer Churn Prediction](Machine-Learning/Customer%20Churn%20Prediction/) | Classification model comparison and imbalanced-data evaluation | Python, Pandas, Scikit-learn |
| [Car Price Prediction](Machine-Learning/Car%20Price%20Prediction/) | Regression pipeline with numeric and categorical preprocessing | Python, Pandas, Scikit-learn |
| [Heart Disease Prediction](Machine-Learning/Heart_Disease_Prediction/) · [Live demo](https://hpgamp6ntx2a3erhvh9gqc.streamlit.app/) | Classification pipeline and educational Streamlit interface | Python, Scikit-learn, Streamlit |

### AI & Generative AI

See the [AI Projects index](AI-Projects/README.md).

| Project | What it demonstrates | Technologies |
|---|---|---|
| [VidBrain — YouTube Transcript Assistant](AI-Projects/VidBrain/) · [Live demo](https://hhq5vnpgvfnttshni3fgrl.streamlit.app/) | Transcript-based question answering with RAG | Python, Streamlit, Hugging Face, Groq, FAISS |
| [AI Teaching Assistant](AI-Projects/AI%20Teaching%20Assistant/) | Searches course transcripts and answers with video timestamps | Python, Whisper, Ollama, RAG |

### Recommendation Systems

See the [Recommendation Systems project index](Recommendation%20Systems/README.md).

[Market Basket and Product Recommendation System](Recommendation%20Systems/The%20Market%20Basket%20And%20Bucket%20Recommendation%20System/) — association-rule recommendations, Markov-based next-item prediction and collaborative filtering.

## Deployment guide

The repository contains independent apps and data projects. See the [deployment guide](DEPLOYMENT_GUIDE.md) for hosting options, entry-file paths, required secrets and deployment limitations. Add public demo links only after verifying the deployed app.

## Automated project workflows

These are scheduled data/model workflows, not public web applications. Each successful run stores its output as a GitHub Actions artifact.

| Workflow | Schedule (UTC) | Latest verified run |
|---|---|---|
| [Book Price Intelligence](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019445461) | Daily | Success |
| [Crypto Market Pipeline](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019452342) | Daily | Success |
| [Ford Car Price Model Training](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019729012) | Monthly | Success |
| [Customer Churn Intelligence](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019952546) | Monthly | Success |
| [Customer Churn Prediction](https://github.com/Viraj25789/Ai-Ml/actions/runs/50020202394) | Monthly | Success |

## Automated project workflows

These are scheduled data/model workflows, not public web applications. Each successful run stores its output as a GitHub Actions artifact.

| Workflow | Schedule (UTC) | Latest verified run |
|---|---|---|
| [Book Price Intelligence](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019445461) | Daily | Success |
| [Crypto Market Pipeline](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019452342) | Daily | Success |
| [Ford Car Price Model Training](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019729012) | Monthly | Success |
| [Customer Churn Intelligence](https://github.com/Viraj25789/Ai-Ml/actions/runs/50019952546) | Monthly | Success |
| [Customer Churn Prediction](https://github.com/Viraj25789/Ai-Ml/actions/runs/50020202394) | Monthly | Success |

## Skills demonstrated

- **Programming:** Python
- **Data analysis:** Pandas, NumPy, data cleaning, EDA, Matplotlib
- **Databases:** SQL, SQLite, relational data modeling
- **Machine learning:** Scikit-learn, classification, regression, model evaluation, preprocessing pipelines
- **Data engineering:** REST APIs, web scraping, ETL, validation, logging
- **AI/GenAI:** embeddings, vector similarity search, RAG, local LLM integration
- **Applications:** Streamlit, Flask
- **Engineering:** Git, GitHub Actions, automated testing, documentation

## Repository structure

```text
Ai-Ml/
├── AI-Projects/
│   ├── README.md
│   ├── AI Teaching Assistant/
│   └── VidBrain/
├── Data-Analytics/
│   ├── README.md
│   ├── Book Price Intelligence/
│   ├── Crypto Market Pipeline/
│   └── RetailIQ/
│       ├── README.md
│       ├── VERSION_HISTORY.md
│       ├── retailiq_1/
│       ├── retailiq_2/
│       ├── retailiq_3/
│       └── retailiq_4/
├── Machine-Learning/
│   ├── README.md
│   ├── Car Price Prediction/
│   ├── Customer Churn Intelligence/
│   ├── Customer Churn Prediction/
│   └── Heart_Disease_Prediction/
└── Recommendation Systems/
    ├── README.md
    └── The Market Basket And Bucket Recommendation System/
```

## Getting started

Each project has its own README and requirements file. The root `requirements.txt` is provided for the Heart Disease Prediction Streamlit deployment; other projects should use their own dependency files.

Example virtual environment:

```bash
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS / Linux
source .venv/bin/activate
```

Install dependencies from the selected project's `requirements.txt`, then run its scripts or application as documented.

## Notes

- Numbered versions show project development over time; project overview pages explain the differences and link to the latest documented version.
- Dataset and generated model/index requirements vary by project.
- Machine-learning and health-related applications are educational demonstrations, not professional or medical advice.
- API availability, model downloads and hardware requirements vary by project.

## Contact

**Viraj Parmar** · [GitHub @Viraj25789](https://github.com/Viraj25789)
