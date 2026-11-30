"""FastAPI inference service for the local operations-risk model."""
from pathlib import Path
from typing import Literal
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).with_name("model.joblib")
FEATURES = ["load", "temperature", "vibration", "latency"]
app = FastAPI(title="Predictive Operations API", version="0.1.0")

class PredictionInput(BaseModel):
    load: float = Field(ge=-10, le=10)
    temperature: float = Field(ge=-10, le=10)
    vibration: float = Field(ge=-10, le=10)
    latency: float = Field(ge=-10, le=10)

class PredictionOutput(BaseModel):
    risk_probability: float
    predicted_class: Literal[0, 1]
    model_version: str = "synthetic-demo-v0.1"

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "model_loaded": str(MODEL_PATH.exists()).lower()}

@app.post("/predict", response_model=PredictionOutput)
def predict(payload: PredictionInput) -> PredictionOutput:
    if not MODEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Model artifact missing; run python train.py")
    bundle = joblib.load(MODEL_PATH)
    values = np.array([[getattr(payload, name) for name in FEATURES]], dtype=float)
    probability = float(bundle["model"].predict_proba(values)[0, 1])
    return PredictionOutput(
        risk_probability=probability,
        predicted_class=int(probability >= 0.5),
    )
