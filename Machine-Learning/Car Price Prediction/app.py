"""Interactive Streamlit demo for the Ford used-car price model."""

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from train import (
    CATEGORICAL_FEATURES,
    DATA_PATH,
    MODEL_PATH,
    NUMERIC_FEATURES,
    load_data,
    train,
)

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Ford Car Price Predictor",
    page_icon="🚗",
    layout="wide",
)

st.title("🚗 Ford Used Car Price Predictor")
st.caption(
    "Estimate a Ford car's listing price from its specifications. "
    "This is an educational baseline model, not an official valuation."
)


@st.cache_data
def get_dataset():
    return load_data(DATA_PATH)


@st.cache_resource
def get_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    model, _ = train()
    return model


try:
    data = get_dataset()
    model = get_model()
except Exception as exc:
    st.error("The dataset or model could not be loaded.")
    st.exception(exc)
    st.stop()

with st.sidebar:
    st.header("About this demo")
    st.write("**Model:** Linear Regression")
    st.write("**Dataset:** Ford used-car listings")
    st.write(f"**Valid records:** {len(data):,}")
    st.write("**Inputs:** 8 vehicle features")
    st.divider()
    st.caption(
        "Predictions reflect patterns in the supplied dataset. "
        "Actual prices also depend on vehicle condition, service history, "
        "accidents, location and current market demand."
    )

st.subheader("Enter vehicle details")
left, right = st.columns(2)

with left:
    model_options = sorted(data["model"].dropna().astype(str).unique())
    selected_model = st.selectbox("Ford model", model_options)

    year_values = pd.to_numeric(data["year"], errors="coerce").dropna()
    year_min, year_max = int(year_values.min()), int(year_values.max())
    selected_year = st.slider(
        "Manufacturing year", year_min, year_max, min(year_max, 2019)
    )

    transmission_options = sorted(
        data["transmission"].dropna().astype(str).unique()
    )
    selected_transmission = st.selectbox("Transmission", transmission_options)

    fuel_options = sorted(data["fuelType"].dropna().astype(str).unique())
    selected_fuel = st.selectbox("Fuel type", fuel_options)

with right:
    mileage_values = pd.to_numeric(data["mileage"], errors="coerce").dropna()
    mileage_min, mileage_max = int(mileage_values.min()), int(mileage_values.max())
    selected_mileage = st.number_input(
        "Mileage (miles)",
        min_value=0,
        max_value=max(mileage_max, 1),
        value=min(30000, max(mileage_max, 1)),
        step=1000,
    )

    tax_values = pd.to_numeric(data["tax"], errors="coerce").dropna()
    tax_min, tax_max = int(tax_values.min()), int(tax_values.max())
    selected_tax = st.number_input(
        "Annual road tax (£)",
        min_value=0,
        max_value=max(tax_max, 1),
        value=min(150, max(tax_max, 1)),
        step=5,
    )

    mpg_values = pd.to_numeric(data["mpg"], errors="coerce").dropna()
    mpg_min, mpg_max = float(mpg_values.min()), float(mpg_values.max())
    selected_mpg = st.number_input(
        "Fuel economy (MPG)",
        min_value=0.0,
        max_value=max(mpg_max, 0.1),
        value=min(50.0, max(mpg_max, 0.1)),
        step=1.0,
    )

    engine_values = pd.to_numeric(data["engineSize"], errors="coerce").dropna()
    engine_min, engine_max = float(engine_values.min()), float(engine_values.max())
    selected_engine = st.number_input(
        "Engine size (litres)",
        min_value=0.0,
        max_value=max(engine_max, 0.1),
        value=min(1.5, max(engine_max, 0.1)),
        step=0.1,
    )

if st.button("Estimate car price", type="primary", use_container_width=True):
    if selected_mileage < 0 or selected_tax < 0 or selected_mpg <= 0 or selected_engine <= 0:
        st.warning("Enter valid positive values for mileage, MPG and engine size.")
    else:
        vehicle = pd.DataFrame(
            [{
                "year": selected_year,
                "mileage": selected_mileage,
                "tax": selected_tax,
                "mpg": selected_mpg,
                "engineSize": selected_engine,
                "model": selected_model,
                "transmission": selected_transmission,
                "fuelType": selected_fuel,
            }],
            columns=NUMERIC_FEATURES + CATEGORICAL_FEATURES,
        )
        prediction = float(model.predict(vehicle)[0])
        if prediction <= 0:
            st.warning(
                "The model returned a non-positive estimate for these details. "
                "Try a different combination within the dataset's ranges."
            )
        else:
            st.success("Estimated dataset price")
            st.markdown(f"## £{prediction:,.0f}")
            st.caption(
                "This is a model estimate, not a guaranteed selling price. "
                "Compare it with current listings before making a decision."
            )

with st.expander("How this prediction works"):
    st.write(
        "The app sends your eight inputs to the same preprocessing and "
        "Linear Regression pipeline used by the project's training script. "
        "Missing values are imputed and categories are one-hot encoded "
        "inside that pipeline."
    )
    st.write(
        "The model is trained from the included Ford dataset the first time "
        "the app starts if no saved model file is available. Streamlit caches "
        "the loaded model for subsequent interactions."
    )

st.divider()
st.caption("Project demo • Built with Python, Pandas, Scikit-learn and Streamlit")
