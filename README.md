# Online Shoppers Purchasing Intention Prediction

## Project overview
This project uses the UCI Online Shoppers Purchasing Intention dataset to predict whether an online browsing session results in a purchase (`Revenue`: True/False).

The starter implementation:
1. Loads and explores the dataset.
2. Checks missing values and duplicate rows.
3. Performs exploratory data analysis (EDA).
4. Preprocesses numerical and categorical columns.
5. Trains and compares Logistic Regression, Decision Tree and Random Forest classifiers.
6. Evaluates models using precision, recall, F1-score, ROC-AUC, PR-AUC and a confusion matrix.
7. Saves the best model and its preprocessing pipeline for future predictions.
8. Shows feature importance for the Random Forest model.

## Dataset
Download the CSV from the official UCI page:
https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset

Place the downloaded CSV in the `data/` folder and name it:
`online_shoppers_intention.csv`

The CSV normally contains 12,330 sessions, 17 input attributes and the target column `Revenue`.

## Setup
Use Python 3.10 or newer if possible.

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run
From the project root folder:

```bash
python src/train_model.py
```

Create the `src` folder and save the provided `train_model.py` code there.

The script creates evaluation reports and charts inside `outputs/`, and saves the trained pipeline in `outputs/best_model.joblib`.

## Make a prediction
After training, run:
```bash
python src/predict.py
```

Edit the sample input dictionary in `predict.py` to try different session values. Use values that match the dataset columns and categories.

## Important methodology notes
- The target is `Revenue`.
- `Revenue` must not be included among input features.
- The data is imbalanced, so accuracy alone is not enough.
- The code uses a stratified train/test split.
- The preprocessing pipeline is fitted only on training data to reduce data leakage.
- The test set is not resampled.
- Model choice should be based on suitable metrics and the project's evaluation requirements, not accuracy alone.
- Report actual results produced by your run. Do not copy or invent performance numbers.

## Suggested ZIP contents
Include:
- `data/online_shoppers_intention.csv` (if redistribution is allowed by your course; otherwise include the official dataset link and download instructions)
- `src/train_model.py`
- `src/predict.py`
- `requirements.txt`
- `outputs/` charts and evaluation results
- `README.md`
- `report/Project_Report.docx` or PDF
- `presentation/Project_Presentation.pptx` (if required)

Do not include `.venv/`, `__pycache__/`, temporary files or large unnecessary files.
