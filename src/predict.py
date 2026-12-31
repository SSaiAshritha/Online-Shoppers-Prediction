"""
Example prediction using the saved full preprocessing + model pipeline.
Run after train_model.py:
    python src/predict.py
"""

from pathlib import Path
import joblib
import pandas as pd
# Load the trained model
ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "outputs" / "best_model.joblib"

if not MODEL_PATH.exists():
    raise FileNotFoundError("Model not found. Run python src/train_model.py first.")

model = joblib.load(MODEL_PATH)

#sample input data
sample_session = pd.DataFrame([{
    "Administrative": 2,
    "Administrative_Duration": 30.0,
    "Informational": 1,
    "Informational_Duration": 15.0,
    "ProductRelated": 8,
    "ProductRelated_Duration": 450.0,
    "BounceRates": 0.02,
    "ExitRates": 0.04,
    "PageValues": 12.0,
    "SpecialDay": 0.0,
    "Month": "May",
    "OperatingSystems": 2,
    "Browser": 2,
    "Region": 1,
    "TrafficType": 2,
    "VisitorType": "Returning_Visitor",
    "Weekend": True
}])
# Make prediction
prediction = int(model.predict(sample_session)[0])
probability = float(model.predict_proba(sample_session)[0][1])

print("Prediction:", "Purchase likely" if prediction == 1 else "Purchase unlikely")
print(f"Estimated purchase probability: {probability:.2%}")
print("Note: This is a model estimate, not a guarantee of a future purchase.")
