# Project Report: Online Shoppers Purchasing Intention Prediction

## 1. Title
Online Shoppers Purchasing Intention Prediction Using Machine Learning

## 2. Abstract
Write a short summary of the problem, dataset, methods, best model and actual results from your experiment.

## 3. Introduction
Explain why online retailers want to understand whether browsing sessions lead to purchases.

## 4. Problem Statement
Predict the binary target `Revenue` (True/False) from browsing-session and visitor attributes.

## 5. Objectives
- Explore and understand the UCI dataset.
- Clean and preprocess the input data.
- Discover patterns through EDA.
- Train and compare classification algorithms.
- Evaluate models using metrics suitable for imbalanced data.
- Identify influential features.
- Save the model for future predictions.

## 6. Dataset Description
Source: UCI Machine Learning Repository, Online Shoppers Purchasing Intention Dataset.
Number of sessions: 12,330 (verify against the downloaded file).
Input attributes: 17.
Target: Revenue.
Describe numerical and categorical variables.

## 7. Methodology
Describe data inspection, duplicate handling, train/test split, preprocessing, encoding, scaling, class imbalance handling and model training.

## 8. Exploratory Data Analysis
Insert your own charts:
- Target class distribution
- Purchase rate by month
- Purchase rate by visitor type
- Numerical feature distributions
- Correlation heatmap

Explain what each chart shows. Do not claim a relationship unless your analysis supports it.

## 9. Models
Describe Logistic Regression, Decision Tree and Random Forest, and why you selected them.

## 10. Evaluation
Insert your actual model comparison table:
Accuracy, Precision, Recall, F1-score, ROC-AUC and PR-AUC.
Include confusion matrix and classification report.
Explain false positives and false negatives.

## 11. Feature Importance
Insert the feature importance chart if available. Explain that model feature importance indicates predictive contribution, not necessarily causation.

## 12. Deployment / Future Use
Explain how the saved model can be loaded for predictions. Describe a possible web application/API integration.

## 13. Limitations
- Predictions are estimates, not guarantees.
- Dataset represents historical sessions and may not represent every current online store.
- Model performance may change with different customer populations or time periods.

## 14. Conclusion
Summarise what you implemented and the actual findings.

## 15. References
- UCI Online Shoppers Purchasing Intention Dataset: https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset
- Scikit-learn documentation: https://scikit-learn.org/stable/
