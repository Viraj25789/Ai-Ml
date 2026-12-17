# Ford Car Price Prediction

A regression project that estimates the selling price of used Ford cars from vehicle specifications.

## Business problem

Used-car prices vary with model, age, mileage, transmission, fuel type, tax, fuel economy and engine size. This project explores those relationships and builds a reproducible baseline model to estimate car prices.

## Dataset

The project uses the Ford used-car dataset in `data/ford.csv`.

**Target:** `price`

**Features:** `model`, `year`, `transmission`, `mileage`, `fuelType`, `tax`, `mpg`, and `engineSize`.

## Modeling workflow

The recommended, reproducible training workflow is implemented in `train.py`:

1. Validate required columns and remove rows with missing target prices.
2. Split data into training and holdout sets (80/20, fixed random seed).
3. Impute missing numeric values with the median and scale numeric features.
4. Impute missing categorical values with the most frequent value and one-hot encode categories.
5. Fit preprocessing and Linear Regression together in a Scikit-learn Pipeline. All preprocessing is learned from the training split only.
6. Evaluate on the untouched holdout set using MAE, RMSE, R² and adjusted R².
7. Save the fitted pipeline to `models/ford_price_model.joblib`.

The notebook `main.ipynb` is retained as an exploratory learning artifact. Use `train.py` for the clean training and evaluation workflow.

## Project structure

```text
Car Price Prediction/
├── data/
│   └── ford.csv
├── models/                 # Created when training runs
├── tests/
│   └── test_train.py
├── main.ipynb              # Exploratory analysis
├── train.py                # Reproducible model pipeline
├── app.py                  # Streamlit prediction demo
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the interactive demo

Install the project dependencies, then run:

```bash
streamlit run app.py
```

The app loads the saved model when available. If no model file exists, it trains the existing pipeline from `data/ford.csv` on first startup and caches the result for the session. No API key is required.

## Deploy the demo

To deploy the app on Streamlit Community Cloud, use the repository `Viraj25789/Ai-Ml` with these settings:

- Entry file: `Machine-Learning/Car Price Prediction/app.py`
- Branch: `main`
- Dependency file: repository-root `requirements.txt`

See the repository's `DEPLOYMENT_GUIDE.md` for the setup steps. Publish a live URL here only after the public app has been tested.

## Train the model

Run from this project directory:

```bash
python train.py
```

The script prints holdout metrics and creates `models/ford_price_model.joblib`.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Evaluation metrics

- **MAE:** average absolute prediction error, in the dataset's price units.
- **RMSE:** penalizes larger prediction errors more heavily.
- **R²:** proportion of target variation explained by the model.
- **Adjusted R²:** R² adjusted for the number of input features; omitted when the holdout sample is too small for a valid calculation.

## Limitations

- This is a baseline Linear Regression model, not a production vehicle valuation service.
- The data represents Ford listings and may not generalize to other brands, regions or market periods.
- Prices depend on factors not present in the dataset, such as condition, service history, accident history and location.
- Model performance should be judged from the holdout metrics printed by the training script, not assumed in advance.

## Tech stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Joblib, Jupyter and unittest.
