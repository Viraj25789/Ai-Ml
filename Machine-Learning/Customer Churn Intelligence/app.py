"""Streamlit demo for the Telco Customer Churn Intelligence project."""
from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"

st.set_page_config(page_title="Customer Churn Intelligence", page_icon="📡", layout="wide")
st.title("Customer Churn Intelligence")
st.caption("Explore telecom customer churn patterns and estimate churn risk with a Logistic Regression baseline.")

if not DATA_PATH.is_file():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()


@st.cache_resource(show_spinner="Preparing data and training the Logistic Regression model...")
def prepare_and_train():
    data = pd.read_csv(DATA_PATH)
    data["TotalCharges"] = pd.to_numeric(
        data["TotalCharges"].astype("string").str.strip().replace("", pd.NA),
        errors="coerce",
    )
    data["TotalCharges"] = data["TotalCharges"].fillna(0)
    data = data.dropna(subset=["Churn"]).copy()

    X = data.drop(columns=["customerID", "Churn"])
    y = data["Churn"].map({"No": 0, "Yes": 1})
    if y.isna().any():
        raise ValueError("Unexpected values found in the Churn column.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    categorical = X_train.select_dtypes(include=["object"]).columns.tolist()
    numerical = X_train.select_dtypes(include=["number"]).columns.tolist()

    preprocessor = ColumnTransformer(transformers=[
        ("num", Pipeline([("imputer", SimpleImputer(strategy="median"))]), numerical),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]), categorical),
    ])
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    metrics = {
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, zero_division=0),
        "Recall": recall_score(y_test, predictions, zero_division=0),
        "F1 score": f1_score(y_test, predictions, zero_division=0),
    }
    return data, X, model, metrics, y


try:
    data, features, model, metrics, target = prepare_and_train()
except Exception as exc:
    st.exception(exc)
    st.stop()

st.subheader("Dataset overview")
a, b, c = st.columns(3)
a.metric("Customer records", f"{len(data):,}")
b.metric("Churn rate", f"{(target.mean() * 100):.1f}%")
c.metric("Input features", len(features.columns))

st.subheader("Exploratory insights")
left, right = st.columns(2)
with left:
    churn_counts = data["Churn"].value_counts().rename_axis("Churn").reset_index(name="Customers")
    st.write("**Customer churn distribution**")
    st.bar_chart(churn_counts.set_index("Churn"))
with right:
    contract_rates = (
        data.groupby("Contract", observed=False)["Churn"]
        .apply(lambda values: (values == "Yes").mean() * 100)
        .sort_values(ascending=False)
        .rename("Churn rate (%)")
        .reset_index()
    )
    st.write("**Churn rate by contract type**")
    st.bar_chart(contract_rates.set_index("Contract"))

st.subheader("Baseline model evaluation")
metric_cols = st.columns(4)
for col, (label, value) in zip(metric_cols, metrics.items()):
    col.metric(label, f"{value:.3f}")
st.caption("Metrics use a stratified 80/20 holdout split. This is a baseline model, not a production retention system.")

st.subheader("Try a customer profile")
st.write("Enter a customer's service and account details to estimate churn probability.")
with st.form("telco_customer"):
    values = {}
    columns = st.columns(2)
    for index, name in enumerate(features.columns):
        series = features[name]
        with columns[index % 2]:
            if pd.api.types.is_numeric_dtype(series):
                default = float(series.median())
                minimum = float(series.min())
                maximum = float(series.max())
                if minimum == maximum:
                    values[name] = st.number_input(name, value=default)
                else:
                    values[name] = st.number_input(
                        name, min_value=minimum, max_value=maximum,
                        value=min(max(default, minimum), maximum)
                    )
            else:
                options = sorted(series.dropna().astype(str).unique().tolist())
                values[name] = st.selectbox(name, options)
    submitted = st.form_submit_button("Estimate churn")

if submitted:
    customer = pd.DataFrame([values], columns=features.columns)
    prediction = int(model.predict(customer)[0])
    probability = float(model.predict_proba(customer)[0][1])
    if prediction == 1:
        st.warning("The model estimates this customer is at higher risk of churn.")
    else:
        st.success("The model estimates this customer is less likely to churn.")
    st.metric("Estimated churn probability", f"{probability:.1%}")

st.divider()
st.caption("Educational portfolio project. The dataset contains historical telecom customer records; predictions do not establish causation or guarantee future behaviour.")
