# Project — Predictive Operations API

## Status
Runnable synthetic-data baseline: model training, saved artifact, FastAPI inference endpoint, and request validation tests.

## Run
```bash
python -m venv .venv
# activate the environment
pip install -r requirements.txt
python train.py
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs`. Example request:
```json
{"load": 1.2, "temperature": 0.4, "vibration": 1.8, "latency": -0.2}
```

## Important
This model uses synthetic features and labels solely to demonstrate the training/serving path. It is not a real equipment-risk model and must not be used for operational decisions.

## Next
Replace synthetic data with a licensed domain dataset; define prediction-time features; use time/group-aware validation; calibrate probabilities; add model metadata, input monitoring, authentication, and tests.
