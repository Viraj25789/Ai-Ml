"""Interactive Streamlit demo for the Customer Churn Prediction project."""
from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "dataset-training.csv"

st.set_page_config(page_title="Customer Churn Prediction", page_icon="📊", layout="wide")
st.title("Customer Churn Prediction")
st.caption("Educational machine-learning demo: compare classifiers and estimate churn risk from customer details.")

if not DATA_PATH.is_file():
    st.error(f"Training dataset not found: {DATA_PATH}")
    st.stop()


@st.cache_resource(show_spinner="Training and evaluating the models...")
def train_models():
    data = pd.read_csv(DATA_PATH)
    data = data.dropna(how="all").dropna(subset=["Churn"]).copy()
    data = data.drop(columns=["CustomerID"], errors="ignore")

    X = data.drop(columns=["Churn"])
    y = data["Churn"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    categorical = X_train.select_dtypes(include=["object", "category"]).columns.tolist()
    numeric = X_train.select_dtypes(include=["number"]).columns.tolist()

    preprocessor = ColumnTransformer(transformers=[
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]), numeric),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]), categorical),
    ])

    estimators = {
        "Logistic Regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=10, class_weight="balanced", random_state=42
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=200, max_depth=15, class_weight="balanced_subsample",
            random_state=42, n_jobs=-1
        ),
    }

    fitted = {}
    rows = []
    for name, estimator in estimators.items():
        pipeline = Pipeline([
            ("preprocessor", preprocessor),
            ("model", estimator),
        ])
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        fitted[name] = pipeline
        rows.append({
            "Model": name,
            "Accuracy": accuracy_score(y_test, predictions),
            "Precision": precision_score(y_test, predictions, zero_division=0),
            "Recall": recall_score(y_test, predictions, zero_division=0),
            "F1 score": f1_score(y_test, predictions, zero_division=0),
        })

    metrics = pd.DataFrame(rows).sort_values("F1 score", ascending=False)
    return data, X, fitted, metrics


try:
    data, features, models, metrics = train_models()
except Exception as exc:
    st.exception(exc)
    st.stop()

st.subheader("Model comparison")
st.write("Models are trained with a stratified 80/20 split. Preprocessing is fitted inside each pipeline.")
st.dataframe(metrics.style.format({
    "Accuracy": "{:.3f}", "Precision": "{:.3f}",
    "Recall": "{:.3f}", "F1 score": "{:.3f}",
}), use_container_width=True, hide_index=True)

best_name = metrics.iloc[0]["Model"]
best_model = models[best_name]
st.info(f"Selected model: **{best_name}** (highest holdout F1 score in this run).")

st.subheader("Try a customer profile")
st.write("Enter customer details below. The prediction is an estimate from this educational dataset, not a guarantee of future behaviour.")

with st.form("customer_profile"):
    inputs = {}
    columns = st.columns(2)
    for index, column in enumerate(features.columns):
        series = features[column]
        with columns[index % 2]:
            if pd.api.types.is_numeric_dtype(series):
                median = float(series.median())
                minimum = float(series.min())
                maximum = float(series.max())
                if minimum == maximum:
                    inputs[column] = st.number_input(column, value=median)
                else:
                    inputs[column] = st.number_input(
                        column, min_value=minimum, max_value=maximum,
                        value=min(max(median, minimum), maximum)
                    )
            else:
                options = sorted(series.dropna().astype(str).unique().tolist())
                if not options:
                    options = ["Unknown"]
                inputs[column] = st.selectbox(column, options)

    submitted = st.form_submit_button("Predict churn")

if submitted:
    profile = pd.DataFrame([inputs], columns=features.columns)
    prediction = best_model.predict(profile)[0]
    probabilities = best_model.predict_proba(profile)[0]
    classes = list(best_model.classes_)
    churn_index = classes.index(1) if 1 in classes else None
    probability = float(probabilities[churn_index]) if churn_index is not None else None

    if prediction == 1:
        st.warning("The model predicts that this customer may churn.")
    else:
        st.success("The model predicts that this customer may stay.")

    if probability is not None:
        st.metric("Estimated churn probability", f"{probability:.1%}")

st.divider()
st.caption("Portfolio demonstration only. Predictions reflect the supplied dataset and model assumptions; they should not be used as the sole basis for business decisions.")
