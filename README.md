# Online Shoppers Purchase Prediction

## Project Description

This project predicts the likelihood of an online shopper making a purchase using Machine Learning.

The web application is developed using Flask for the backend and HTML, CSS, and JavaScript for the frontend.

## Problem Statement

In online shopping, many visitors browse products on e-commerce websites without completing a purchase. Understanding customer purchasing behaviour is important for improving business performance and customer engagement.

This project aims to predict whether an online shopper is likely to make a purchase based on their browsing behaviour and website interaction details using a trained Machine Learning model.

## Project Objectives

- To analyse online shoppers' browsing behaviour.
- To identify factors that influence customers' purchasing decisions.
- To predict the likelihood of an online shopper making a purchase.
- To develop a user-friendly web application using Flask.
- To display purchase probability and prediction results.
- To demonstrate the application of Machine Learning in e-commerce.

## Dataset Description

The project uses online shoppers' browsing and session-related information to predict purchasing behaviour.

The input features include:

- Administrative
- Administrative Duration
- Informational
- Informational Duration
- Product Related
- Product Related Duration
- Bounce Rate
- Exit Rate
- Page Values
- Special Day Proximity
- Operating System
- Region
- Visitor Type
- Weekend
- Month
- Browser
- Traffic Type

These features are used by the trained Machine Learning model to generate purchase predictions.

## Technologies Used

- Python
- Flask
- Machine Learning
- HTML
- CSS
- JavaScript
- Joblib

## Project Structure

```text

Online-Shoppers-Prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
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

- Python installed on your computer.
- Visual Studio Code or another code editor.
- Git (optional, for cloning the repository).

### Installation Steps

1. Clone or download this repository.

```bash
git clone https://github.com/SSaiAshritha/Online-Shoppers-Prediction.git
```

2. Open the project folder.

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install -r requirements.txt
```

6. Run the Flask application:

```bash
python app.py
```

7. Open the local URL displayed in the terminal in your browser.

Example:

```text
http://127.0.0.1:5000
```

## Model

The trained Machine Learning model is stored in the outputs folder as:

`best_model.joblib`

The Flask backend loads this trained model and uses the customer browsing information entered through the web interface to generate predictions.


## Model Analysis and Visualizations

The dataset and trained Machine Learning model were analysed using different visualizations to understand customer purchasing behaviour and evaluate model performance.

### 1. Target Distribution

This visualization shows the distribution of purchase and non-purchase sessions in the dataset.

![Target Distribution](outputs/visualizations/target_distribution.png)

### 2. Correlation Heatmap

The correlation heatmap represents the relationships between numerical features and helps identify correlations among customer browsing behaviour attributes.

![Correlation Heatmap](outputs/visualizations/correlation_heatmap.png)

### 3. Feature Importance

Feature importance identifies the most influential attributes used by the Random Forest model to predict customer purchasing behaviour.

The PageValues feature has the highest importance, followed by ExitRates and ProductRelated_Duration.

![Feature Importance](outputs/visualizations/feature_importance.png)

### 4. Confusion Matrix

The confusion matrix evaluates the classification performance of the Random Forest model by comparing actual and predicted purchase outcomes.

![Confusion Matrix](outputs/visualizations/confusion_matrix.png)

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
6. The application displays the purchase probability and prediction result.

## Model Evaluation

The trained Machine Learning model is used to predict the likelihood of an online shopper making a purchase.

The following evaluation metrics can be used to assess model performance:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score

These metrics help evaluate the model's ability to classify customer purchasing behaviour.

**Note:** Actual numerical evaluation scores should be added here using the model's evaluation results. Individual prediction probabilities are not model evaluation metrics.

## Testing Results

The web application was tested using different customer browsing behaviours.

| Test Case | Purchase Probability | Prediction |
|---|---:|---|
| Test 1 – High Engagement | 68.54% | Purchase Likely |
| Test 2 – Low Engagement | 1.74% | Purchase Unlikely |
| Test 3 – Average Behaviour | 52.19% | Purchase Likely |

The results demonstrate that the application generates purchase probabilities for different customer input combinations.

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
- Provides purchase probability predictions.
- Offers a simple and interactive user interface.
- Demonstrates the practical use of Machine Learning in e-commerce.
- Integrates a trained model with a Flask web application.

## Future Enhancements

- Improve prediction performance through model tuning.
- Add more interactive visualisations.
- Deploy the application online.
- Enhance the user interface.
- Integrate additional customer behaviour features.

## Conclusion

The Online Shoppers Purchase Prediction project demonstrates how Machine Learning can be used to predict customer purchasing behaviour in an e-commerce environment.

The project integrates a trained Machine Learning model with a Flask-based web application to provide purchase probability predictions through a user-friendly interface.

## Author

**SSaiAshritha**

GitHub Repository:

https://github.com/SSaiAshritha/Online-Shoppers-Prediction
