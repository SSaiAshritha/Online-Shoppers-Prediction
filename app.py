from pathlib import Path
import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "outputs" / "best_model.joblib"

app = Flask(__name__)

FEATURES = [
    "Administrative", "Administrative_Duration",
    "Informational", "Informational_Duration",
    "ProductRelated", "ProductRelated_Duration",
    "BounceRates", "ExitRates", "PageValues", "SpecialDay",
    "Month", "OperatingSystems", "Browser", "Region",
    "TrafficType", "VisitorType", "Weekend"
]

model = None
model_error = None
try:
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)
    else:
        model_error = "Model file not found. Put best_model.joblib inside the outputs folder."
except Exception as exc:
    model_error = f"Could not load model: {exc}"


@app.get("/")
def home():
    return render_template("index.html", model_ready=model is not None, model_error=model_error)


@app.post("/predict")
def predict():
    if model is None:
        return jsonify({"error": model_error or "Model is not available."}), 503

    try:
        payload = request.get_json(force=True)
        row = {
            "Administrative": int(payload["Administrative"]),
            "Administrative_Duration": float(payload["Administrative_Duration"]),
            "Informational": int(payload["Informational"]),
            "Informational_Duration": float(payload["Informational_Duration"]),
            "ProductRelated": int(payload["ProductRelated"]),
            "ProductRelated_Duration": float(payload["ProductRelated_Duration"]),
            "BounceRates": float(payload["BounceRates"]),
            "ExitRates": float(payload["ExitRates"]),
            "PageValues": float(payload["PageValues"]),
            "SpecialDay": float(payload["SpecialDay"]),
            "Month": str(payload["Month"]),
            "OperatingSystems": int(payload["OperatingSystems"]),
            "Browser": int(payload["Browser"]),
            "Region": int(payload["Region"]),
            "TrafficType": int(payload["TrafficType"]),
            "VisitorType": str(payload["VisitorType"]),
            "Weekend": str(payload["Weekend"])
        }
        frame = pd.DataFrame([row], columns=FEATURES)
        prediction = int(model.predict(frame)[0])
        probability = float(model.predict_proba(frame)[0][1])
        return jsonify({
            "prediction": prediction,
            "label": "Purchase likely" if prediction == 1 else "Purchase unlikely",
            "probability": round(probability * 100, 2),
            "message": (
                "The model estimates a stronger chance that this session will end in a purchase."
                if prediction == 1 else
                "The model estimates a lower chance that this session will end in a purchase."
            )
        })
    except (KeyError, TypeError, ValueError) as exc:
        return jsonify({"error": f"Please check the entered values: {exc}"}), 400
    except Exception as exc:
        return jsonify({"error": f"Prediction failed: {exc}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
