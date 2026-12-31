# Online Shoppers Purchase Prediction

## Project Description

Online Shoppers Purchase Prediction is a Machine Learning-based project that predicts whether an online shopper is likely to make a purchase based on their browsing behaviour and website interaction details.

The project uses the UCI Online Shoppers Purchasing Intention Dataset and implements Machine Learning algorithms to analyse customer purchasing patterns.

A Flask-based web application provides an interactive interface where users can enter customer browsing information and receive purchase predictions along with probability scores.

## Problem Statement

In online shopping, many visitors browse products on e-commerce websites without completing a purchase. Understanding customer purchasing behaviour is important for improving business performance, customer engagement and marketing strategies.

This project aims to predict whether an online shopper is likely to make a purchase based on browsing behaviour and website interaction details using Machine Learning techniques.

## Project Objectives

- To analyse online shoppers' browsing behaviour.
- To identify factors that influence customers' purchasing decisions.
- To predict the likelihood of an online shopper making a purchase.
- To develop a user-friendly web application using Flask.
- To display purchase probability and prediction results.
- To demonstrate the application of Machine Learning in e-commerce.

## Dataset Description

The project uses the **Online Shoppers Purchasing Intention Dataset** from the UCI Machine Learning Repository.

The dataset contains 12,330 online shopping sessions with 17 input attributes and one target variable called `Revenue`.

The target variable indicates whether a browsing session resulted in a purchase.

### Input Features

The dataset includes the following features:

- Administrative
- Administrative Duration
- Informational
- Informational Duration
- Product Related
- Product Related Duration
- Bounce Rate
- Exit Rate
- Page Values
- Special Day
- Operating Systems
- Region
- Visitor Type
- Weekend
- Month
- Browser
- Traffic Type

**Target Variable:** Revenue (Purchase / No Purchase)

Dataset Source:

https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset

## Technologies Used

- Python
- Flask
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Joblib
- HTML
- CSS
- JavaScript
- Git and GitHub

## Machine Learning Approach

The project uses supervised Machine Learning classification techniques to predict customer purchasing intention.

The implementation includes:

1. Data Loading and Exploration
2. Missing Value and Duplicate Checking
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Numerical and Categorical Feature Handling
6. Model Training
7. Model Comparison
8. Model Evaluation
9. Feature Importance Analysis
10. Saving the Best Performing Model

### Algorithms Considered

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

The Random Forest model is used for the visualized model evaluation and feature importance analysis.

The trained model is saved using Joblib for integration with the prediction application.

## Project Structure

```text
Online-Shoppers-Prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── online_shoppers_intention.csv
│
├── outputs/
│   ├── best_model.joblib
│   ├── best_model_name.txt
│   └── visualizations/
│       ├── confusion_matrix.png
│       ├── correlation_heatmap.png
│       ├── feature_importance.png
│       └── target_distribution.png
│
├── report/
│   ├── best_model_classification_report.csv
│   ├── dataset_summary.json
│   ├── feature_importance.csv
│   ├── model_comparison.csv
│   └── REPORT_TEMPLATE.md
│
├── src/
│   ├── train_model.py
│   └── predict.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── Screenshots/
    ├── home_page/
    ├── purchase_likely/
    ├── purchase_unlikely/
    └── average_test/
```

## Installation and Execution

### Prerequisites

- Python 3.10 or newer
- Visual Studio Code or another code editor
- Git

### Installation Steps

**1. Clone the repository**

```bash
git clone https://github.com/SSaiAshritha/Online-Shoppers-Prediction.git
```

**2. Navigate to the project directory**

```bash
cd Online-Shoppers-Prediction
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment on Windows**

```powershell
.venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Flask application**

```bash
python app.py
```

**7. Open the application in your browser**

```text
http://127.0.0.1:5000
```

## Model

The trained Machine Learning model is stored in the `outputs` folder.

Model file:

`outputs/best_model.joblib`

The Flask backend loads the saved model and uses the customer browsing information entered through the web interface to generate predictions.

The model predicts the likelihood of a customer completing an online purchase.

## Model Analysis and Visualizations

Different visualizations were generated to understand customer purchasing behaviour, explore relationships between dataset features and evaluate the classification model.

### 1. Target Distribution

This visualization represents the distribution of purchase and non-purchase sessions in the dataset.

It helps identify the class imbalance between customers who complete purchases and those who do not.

![Target Distribution](outputs/visualizations/target_distribution.png)

### 2. Correlation Heatmap

The correlation heatmap illustrates relationships between numerical features in the dataset.

It helps identify positively and negatively correlated features and provides insights into customer browsing behaviour.

![Correlation Heatmap](outputs/visualizations/correlation_heatmap.png)

### 3. Feature Importance

Feature importance identifies the attributes that contribute most to the Random Forest model's predictions.

The analysis highlights the following important features:

- PageValues
- ExitRates
- ProductRelated_Duration
- ProductRelated
- BounceRates

PageValues has the highest feature importance in the generated visualization.

![Feature Importance](outputs/visualizations/feature_importance.png)

### 4. Confusion Matrix

The confusion matrix evaluates the classification performance of the Random Forest model by comparing actual and predicted purchase outcomes.

The matrix contains:

| Classification Result | Count |
|---|---:|
| True Negative | 1869 |
| False Positive | 190 |
| False Negative | 90 |
| True Positive | 292 |

![Confusion Matrix](outputs/visualizations/confusion_matrix.png)

The model correctly classifies many non-purchase sessions and identifies a substantial portion of actual purchase sessions.

## Features

- User-friendly web interface.
- Customer browsing input fields.
- Purchase probability prediction.
- Purchase likelihood result.
- Flask-based backend integration.
- Machine Learning model integration.
- Interactive prediction interface.

## How the Application Works

1. The user opens the web application.
2. The user enters online shopper browsing information.
3. The frontend sends the input details to the Flask backend.
4. The backend processes the input data.
5. The trained Machine Learning model generates a prediction.
6. The application calculates the purchase probability.
7. The prediction result and probability are displayed on the web interface.

## Model Evaluation

The classification model is evaluated using different performance metrics.

The following metrics are considered:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score

Based on the displayed confusion matrix, the Random Forest model achieves approximately:

| Metric | Score |
|---|---:|
| Accuracy | 88.53% |
| Precision | 60.58% |
| Recall | 76.44% |
| F1-Score | 67.55% |

These values are calculated from the confusion matrix.

The evaluation demonstrates that accuracy alone does not fully represent purchase prediction performance, particularly when the dataset contains imbalanced classes.

## Testing Results

The web application was tested using different customer browsing behaviours.

| Test Case | Purchase Probability | Prediction |
|---|---:|---|
| Test 1 – High Engagement | 68.54% | Purchase Likely |
| Test 2 – Low Engagement | 1.74% | Purchase Unlikely |
| Test 3 – Average Behaviour | 52.19% | Purchase Likely |

These examples demonstrate how the application provides purchase probability predictions for different customer input combinations.

## Application Screenshots

### 1. Home Page

![Home Page](Screenshots/home_page/Screenshot%202026-12-31%20174905.png)

### 2. Purchase Likely Prediction

![Purchase Likely](Screenshots/purchase_likely/Screenshot%202026-12-31%20175317.png)

### 3. Purchase Unlikely Prediction

![Purchase Unlikely](Screenshots/purchase_unlikely/Screenshot%202026-12-31%20175557.png)

### 4. Average Shopping Behaviour

![Average Test](Screenshots/average_test/Screenshot%202026-12-31%20180058.png)

## Advantages

- Helps understand online customer purchasing behaviour.
- Identifies important factors influencing purchasing decisions.
- Provides purchase probability predictions.
- Offers a simple and interactive user interface.
- Demonstrates the practical application of Machine Learning in e-commerce.
- Integrates a trained Machine Learning model with a Flask web application.

## Future Enhancements

- Improve prediction performance through hyperparameter tuning.
- Add more interactive visualizations.
- Deploy the application online.
- Enhance the user interface.
- Integrate additional customer behaviour features.
- Provide more detailed customer behaviour analysis.

## Conclusion

The Online Shoppers Purchase Prediction project demonstrates how Machine Learning can be used to predict customer purchasing behaviour in an e-commerce environment.

By analysing customer browsing patterns and website interaction details, the project identifies factors that influence purchasing decisions and predicts the likelihood of completing an online purchase.

The integration of a trained Machine Learning model with a Flask-based web application provides an interactive platform for generating purchase probability predictions.

## Author

**SSaiAshritha**

GitHub Repository:

https://github.com/SSaiAshritha/Online-Shoppers-Prediction
