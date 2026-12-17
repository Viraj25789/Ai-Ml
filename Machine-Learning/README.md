# Machine Learning Projects

This folder contains educational machine-learning projects covering classification, regression, preprocessing and model evaluation.

## Projects

| Project | Problem type | Main focus | Demo |
|---|---|---|---|
| [Car Price Prediction](Car%20Price%20Prediction/) | Regression | Ford used-car price estimation with a preprocessing and regression pipeline | Local demo instructions only; no current public deployment |
| [Customer Churn Intelligence](Customer%20Churn%20Intelligence/) | Classification + EDA | Telco churn patterns and a Logistic Regression baseline | [Live app](https://nz7dd3uw6nrx79egne9ayn.streamlit.app/) |
| [Customer Churn Prediction](Customer%20Churn%20Prediction/) | Classification | Comparison of Logistic Regression, Decision Tree and Random Forest | [Live app](https://kngrtjevnw9mbd9uovjqlm.streamlit.app/) |
| [Heart Disease Prediction](Heart_Disease_Prediction/) | Classification | Educational model pipeline and Streamlit demonstration | [Live app](https://hpgamp6ntx2a3erhvh9gqc8.streamlit.app/) |

## Why there are two churn projects

These are separate exercises, not duplicate versions of the same project:

- **Customer Churn Intelligence** uses a telecommunications dataset and focuses on understanding churn patterns before training a Logistic Regression baseline.
- **Customer Churn Prediction** uses a different customer dataset and compares multiple classification algorithms.

Keep their datasets, workflows and results separate when explaining them in interviews.

## Common workflow

1. Inspect the dataset and target variable.
2. Clean missing or invalid values.
3. Split training and holdout data before fitting preprocessing.
4. Train a baseline model or compare models.
5. Evaluate with metrics appropriate to the problem.
6. Document assumptions, limitations and measured results.

## Important note

All models here are educational portfolio projects. In particular, the heart-disease model is not clinically validated and must not be used for diagnosis or medical decisions.

Each project has its own README and requirements file. Follow those instructions to set up and run it.
