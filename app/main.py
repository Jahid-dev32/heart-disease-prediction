from fastapi import FastAPI
import joblib
import numpy as np
from pathlib import Path
from app.schemas import HeartDiseaseInput

app = FastAPI(
    title="Heart Disease Prediction API",
    description="Predict heart disease using Machine Learning",
    version="1.0"
)

MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "heart_model.joblib"
model = joblib.load(MODEL_PATH)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/info")
def info():
    return {
        "model": "Random Forest Classifier",
        "dataset": "Heart Disease Dataset",
        "features": 13
    }


@app.post("/predict")
def predict(data: HeartDiseaseInput):
    features = np.array([[
        data.age,
        data.sex,
        data.cp,
        data.trestbps,
        data.chol,
        data.fbs,
        data.restecg,
        data.thalach,
        data.exang,
        data.oldpeak,
        data.slope,
        data.ca,
        data.thal
    ]])

    prediction = int(model.predict(features)[0])

    result = (
        "Heart Disease Detected"
        if prediction == 1
        else "No Heart Disease Detected"
    )

    return {
        "prediction": prediction,
        "result": result
    }
