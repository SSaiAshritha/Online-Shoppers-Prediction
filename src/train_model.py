"""
Online Shoppers Purchasing Intention Prediction
Run from the project root:
    python src/train_model.py
"""

from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, confusion_matrix,
    classification_report, ConfusionMatrixDisplay
)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "online_shoppers_intention.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

RANDOM_STATE = 42
TARGET = "Revenue"


def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}\n"
            "Download it from the UCI repository and place it in data/ "
            "with the filename online_shoppers_intention.csv"
        )

    df = pd.read_csv(DATA_PATH)
    if TARGET not in df.columns:
        raise ValueError(f"Target column '{TARGET}' was not found. Check the CSV.")

    # UCI dataset uses True/False values for Revenue.
    if df[TARGET].dtype == "object":
        df[TARGET] = df[TARGET].astype(str).str.strip().str.lower().map(
            {"true": 1, "false": 0}
        )
    else:
        df[TARGET] = df[TARGET].astype(int)

    if df[TARGET].isna().any():
        raise ValueError("Some Revenue values could not be converted to 0/1.")

    return df


def make_eda(df):
    # Basic dataset summary
    summary = {
        "rows": int(df.shape[0]),
        "columns_including_target": int(df.shape[1]),
        "missing_values_total": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "purchase_sessions": int(df[TARGET].sum()),
        "non_purchase_sessions": int((df[TARGET] == 0).sum()),
        "purchase_rate_percent": round(float(df[TARGET].mean() * 100), 2),
    }
    with open(OUTPUT_DIR / "dataset_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4)

    print("\nDATASET SUMMARY")
    print(df.info())
    print(df.describe(include="all").T)
    print("\nMissing values by column:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nTarget distribution:\n", df[TARGET].value_counts())

    # Do not automatically remove duplicates/outliers without checking their meaning.
    # Plot target distribution.
    plt.figure(figsize=(6, 4))
    sns.countplot(x=TARGET, data=df)
    plt.title("Purchase vs Non-Purchase Sessions")
    plt.xlabel("Revenue (0 = No purchase, 1 = Purchase)")
    plt.ylabel("Number of sessions")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "target_distribution.png", dpi=150)
    plt.close()

    # Correlation heatmap for numeric features only.
    numeric_df = df.select_dtypes(include=np.number)
    plt.figure(figsize=(12, 9))
    sns.heatmap(numeric_df.corr(), cmap="coolwarm", center=0)
    plt.title("Correlation Heatmap - Numerical Features")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=150)
    plt.close()


def main():
    df = load_data()
    make_eda(df)

    # Remove exact duplicate rows after recording their count.
    df = df.drop_duplicates().copy()

    X = df.drop(columns=[TARGET])
    y = df[TARGET].astype(int)

    categorical_features = X.select_dtypes(include=["object", "bool"]).columns.tolist()
    numerical_features = X.select_dtypes(include=["number"]).columns.tolist()

    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    categorical_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer(transformers=[
        ("numeric", numeric_pipeline, numerical_features),
        ("categorical", categorical_pipeline, categorical_features)
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y
    )

    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=2000, class_weight="balanced", random_state=RANDOM_STATE
        ),
        "Decision Tree": DecisionTreeClassifier(
            class_weight="balanced", random_state=RANDOM_STATE,
            min_samples_leaf=5
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=300, class_weight="balanced",
            random_state=RANDOM_STATE, min_samples_leaf=2, n_jobs=-1
        )
    }

    results = []
    fitted_pipelines = {}

    for name, classifier in models.items():
        model_pipeline = Pipeline(steps=[
            ("preprocessor", preprocessor),
            ("classifier", classifier)
        ])

        model_pipeline.fit(X_train, y_train)
        predictions = model_pipeline.predict(X_test)
        probabilities = model_pipeline.predict_proba(X_test)[:, 1]

        scores = {
            "model": name,
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1_score": f1_score(y_test, predictions, zero_division=0),
            "roc_auc": roc_auc_score(y_test, probabilities),
            "pr_auc": average_precision_score(y_test, probabilities)
        }
        results.append(scores)
        fitted_pipelines[name] = model_pipeline

        print(f"\n{name}")
        print(classification_report(
            y_test, predictions,
            target_names=["No Purchase", "Purchase"],
            zero_division=0
        ))

    results_df = pd.DataFrame(results).sort_values(
        by="pr_auc", ascending=False
    )
    results_df.to_csv(OUTPUT_DIR / "model_comparison.csv", index=False)
    print("\nMODEL COMPARISON\n", results_df.to_string(index=False))

    # Select using PR-AUC because the positive class is relatively uncommon.
    best_name = results_df.iloc[0]["model"]
    best_model = fitted_pipelines[best_name]
    best_predictions = best_model.predict(X_test)

    joblib.dump(best_model, OUTPUT_DIR / "best_model.joblib")
    with open(OUTPUT_DIR / "best_model_name.txt", "w", encoding="utf-8") as f:
        f.write(best_name)

    # Save a classification report.
    report = classification_report(
        y_test, best_predictions,
        target_names=["No Purchase", "Purchase"],
        zero_division=0,
        output_dict=True
    )
    pd.DataFrame(report).T.to_csv(OUTPUT_DIR / "best_model_classification_report.csv")

    # Confusion matrix
    cm = confusion_matrix(y_test, best_predictions)
    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm, display_labels=["No Purchase", "Purchase"]
    )
    disp.plot(cmap="Blues", values_format="d")
    plt.title(f"Confusion Matrix - {best_name}")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "confusion_matrix.png", dpi=150)
    plt.close()

    # Feature importance for tree-based models only.
    classifier = best_model.named_steps["classifier"]
    if hasattr(classifier, "feature_importances_"):
        feature_names = best_model.named_steps["preprocessor"].get_feature_names_out()
        importance = pd.DataFrame({
            "feature": feature_names,
            "importance": classifier.feature_importances_
        }).sort_values("importance", ascending=False).head(15)

        importance.to_csv(OUTPUT_DIR / "feature_importance.csv", index=False)
        plt.figure(figsize=(10, 7))
        sns.barplot(data=importance, x="importance", y="feature")
        plt.title(f"Top Feature Importances - {best_name}")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "feature_importance.png", dpi=150)
        plt.close()

    print(f"\nBest model selected by PR-AUC: {best_name}")
    print(f"Outputs saved in: {OUTPUT_DIR}")
    print("Note: Report the metrics produced by your own run; do not assume a target score.")


if __name__ == "__main__":
    main()
