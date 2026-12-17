# Python, Data Analytics & AI/ML Portfolio

![RetailIQ CI](https://github.com/Viraj25789/Ai-Ml/actions/workflows/retailiq-ci.yml/badge.svg) ![VidBrain tests](https://github.com/Viraj25789/Ai-Ml/actions/workflows/vidbrain-tests.yml/badge.svg) ![Heart Disease tests](https://github.com/Viraj25789/Ai-Ml/actions/workflows/heart-disease-prediction.yml/badge.svg)

Practical projects demonstrating Python development, data analytics, machine learning, data pipelines, recommendation systems and retrieval-augmented generation (RAG).

## Featured projects

### Data Analytics & Data Engineering

See the [Data Analytics project index](Data-Analytics/README.md).

| Project | What it demonstrates | Technologies | Demo |
|---|---|---|---|
| [RetailIQ — version history and project overview](Data-Analytics/RetailIQ/) | Retail dashboard, SQL reporting, customer segmentation, optional LLM-assisted SQL and automated testing | Python, SQL, SQLite, Streamlit, Pandas, Scikit-learn | [Live app](https://3n8ydxzcetya44d2igw85x.streamlit.app/) |
| [Crypto Market Pipeline](Data-Analytics/Crypto%20Market%20Pipeline/version_2/) | REST API extraction, validation, historical snapshots and market analysis | Python, Pandas, Requests, SQLite | [Live app](https://3zwwfuschbdosfc93vmgw5.streamlit.app/) |
| [Book Price Intelligence](Data-Analytics/Book%20Price%20Intelligence/version_4/) | Web scraping, data cleaning, database storage and exploratory analysis | Python, BeautifulSoup, Pandas, SQLite | [Live app](https://nqzuequ5b5pk2tccv52esw.streamlit.app/) |

### Machine Learning

See the [Machine Learning project index](Machine-Learning/README.md).

| Project | What it demonstrates | Technologies | Demo |
|---|---|---|---|
| [Customer Churn Intelligence](Machine-Learning/Customer%20Churn%20Intelligence/) | Churn analysis and leakage-aware preprocessing/model pipeline | Python, Pandas, Scikit-learn | [Live app](https://nz7dd3uw6nrx79egne9ayn.streamlit.app/) |
| [Customer Churn Prediction](Machine-Learning/Customer%20Churn%20Prediction/) | Classification model comparison and imbalanced-data evaluation | Python, Pandas, Scikit-learn | [Live app](https://kngrtjevnw9mbd9uovjqlm.streamlit.app/) |
| [Car Price Prediction](Machine-Learning/Car%20Price%20Prediction/) | Ford used-car price regression with numeric and categorical preprocessing | Python, Pandas, Scikit-learn | Local demo instructions only; no current public deployment |
| [Heart Disease Prediction](Machine-Learning/Heart_Disease_Prediction/) | Educational classification pipeline and Streamlit interface | Python, Scikit-learn, Streamlit | [Live app](https://hpgamp6ntx2a3erhvh9gqc8.streamlit.app/) |

### AI & Generative AI

See the [AI Projects index](AI-Projects/README.md).

| Project | What it demonstrates | Technologies | Demo |
|---|---|---|---|
| [VidBrain — YouTube Transcript Assistant](AI-Projects/VidBrain/) | Transcript-based question answering with RAG | Python, Streamlit, Hugging Face, Groq, FAISS | [Live app](https://hhq5vnpgvfnttshni3fgrl.streamlit.app/) |
| [AI Teaching Assistant](AI-Projects/AI%20Teaching%20Assistant/) | Searches course transcripts and answers with video timestamps | Python, Whisper, Ollama, RAG | Local-first project |

### Recommendation Systems

See the [Recommendation Systems project index](Recommendation%20Systems/README.md).

[Market Basket and Product Recommendation System](Recommendation%20Systems/The%20Market%20Basket%20And%20Bucket%20Recommendation%20System/) — association-rule recommendations, Markov-based next-item prediction and collaborative filtering. [Live app](https://market-basket-recommendation-demo.onrender.com/).

## Deployment guide

The repository contains independent apps and data projects. See the [deployment guide](DEPLOYMENT_GUIDE.md) for hosting options, entry-file paths, required secrets and deployment limitations. Public demo links are provided for projects with previously recorded successful deployments; check each app's own README for setup and limitations.

## Automated project workflows

These are scheduled data/model workflows, not public web applications. Successful runs store their outputs as GitHub Actions artifacts.

| Workflow | Schedule (UTC) | Latest recorded run |
|---|---|---|
| [Book Price Intelligence](https://github.com/Viraj25789/Ai-Ml/actions/runs/50043323340) | Daily | Success |
| [Crypto Market Pipeline](https://github.com/Viraj25789/Ai-Ml/actions/runs/50044578779) | Daily | Success |
| [Ford Car Price Model Training](https://github.com/Viraj25789/Ai-Ml/actions/runs/50036587610) | Monthly | Success |
| [Customer Churn Intelligence](https://github.com/Viraj25789/Ai-Ml/actions/runs/50042121544) | Monthly | Success |
| [Customer Churn Prediction](https://github.com/Viraj25789/Ai-Ml/actions/runs/50041126069) | Monthly | Success |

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
│   ├── BookPriceIntelligence/       # Earlier standalone iteration
│   ├── Crypto Market Pipeline/
│   ├── CryptoMarketIntelligence/    # Earlier standalone iteration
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

The similarly named `BookPriceIntelligence` and `CryptoMarketIntelligence` directories are earlier standalone iterations retained for project history. The spaced directories contain the versioned project pipelines currently documented in the index. They are not deleted because they may contain distinct code or historical work.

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
- Publicly tracked SQLite files are retained pending content review; never store real personal, financial or authentication data in a public repository.

## Contact

**Viraj Parmar** · [GitHub @Viraj25789](https://github.com/Viraj25789)
