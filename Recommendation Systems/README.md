# Recommendation Systems

## Market Basket & Product Recommendation System

[Open the project](The%20Market%20Basket%20And%20Bucket%20Recommendation%20System/)

A Flask dashboard that demonstrates three recommendation approaches:

- Association rules for products frequently purchased together.
- User-based collaborative filtering using customer purchase similarity.
- A first-order Markov transition model for next-purchase suggestions.

The optional LSTM module is experimental and is not part of the default dashboard workflow.

## Run locally

Open the project README for its dataset format, dependency installation, and application startup instructions. The application uses transaction CSV data and supports uploading a dataset through its dashboard.

## Limitations

Recommendations depend on the quality and quantity of transaction data. The next-purchase output is pattern-based, not a calibrated probability, and the heuristic churn label is not a trained churn prediction model.
