# Customer Churn Intelligence

An exploratory data analysis and machine-learning project that studies customer churn in a telecommunications dataset and builds a Logistic Regression baseline to identify customers who may leave.

## Project objective

Customer churn is the percentage of customers who stop using a service. The goal is to understand which customer and service characteristics are associated with churn, prepare the data, and evaluate a classification model.

## Dataset

The project uses the Telco Customer Churn CSV stored in `data/WA_Fn-UseC_-Telco-Customer-Churn.csv`.

The dataset contains customer, account, service, billing, and churn information. Examples include tenure, monthly charges, contract type, payment method, internet service, and total charges. The `customerID` field is an identifier and is excluded from model features.

## Workflow

1. Inspect shape, columns, data types, missing values, duplicates, and churn distribution.
2. Convert `TotalCharges` to numeric and handle blank values.
3. Explore churn patterns across contract type, tenure, and monthly charges.
4. Split features and target using a stratified 80/20 train/test split.
5. Impute missing values and one-hot encode categorical features inside a Scikit-learn pipeline.
6. Train Logistic Regression and evaluate accuracy, precision, recall, F1 score, and confusion matrix.
7. Save the complete fitted pipeline from the notebook to `models/churn_logistic_model.pkl`.

## Interactive Streamlit demo

The `app.py` file adds an interactive demonstration alongside the original notebook. It shows churn distribution, churn rate by contract type, holdout metrics, a confusion matrix, and a customer-profile form that estimates churn probability.

The app retrains the Logistic Regression pipeline from the included source CSV when it starts. It does not require a committed model artifact.

### Deploy on Streamlit Community Cloud

- Repository: `Viraj25789/Ai-Ml`
- Branch: `main`
- Main file path: `Machine-Learning/CustomerChurnIntelligence/app.py`

The deployment launcher executes this original app from the project folder. Its separate `requirements.txt` is stored beside the launcher.

### Run locally

From the repository root:

```bash
pip install -r "Machine-Learning/CustomerChurnIntelligence/requirements.txt"
streamlit run "Machine-Learning/CustomerChurnIntelligence/app.py"
```

To run the original notebook, install the notebook dependencies from this project's `requirements.txt`, launch Jupyter from the project folder, and open `notebooks/01_data_understanding.ipynb`.

## Repository structure

```text
Customer Churn Intelligence/
├── app.py
├── data/
│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   └── processed/
│       └── telco_churn_clean.csv
├── models/
│   └── churn_logistic_model.pkl
├── notebooks/
│   └── 01_data_understanding.ipynb
└── requirements.txt
```

## Evaluation and limitations

Metrics describe the held-out portion of this dataset, not guaranteed performance on future customers. Churn patterns are predictive associations and do not prove that a service feature causes churn. This is an educational portfolio project, not a production decision system.

## Tech stack

Python • Pandas • NumPy • Matplotlib • Seaborn • Scikit-learn • Joblib • Jupyter Notebook • Streamlit
