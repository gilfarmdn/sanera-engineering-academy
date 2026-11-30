# Project — Predictive Operations API

## Goal
Train and serve a model that supports one operational prediction, such as daily demand, equipment failure risk, or customer churn.

## Scope decisions
Choose one target, one prediction horizon, and one user action. Avoid a generic AutoML platform.

## Pipeline
Raw data → validation → feature generation → baseline → model training → evaluation → model artifact → inference API.

## Milestones
1. Define target and inference-time features.
2. Establish naive and interpretable baselines.
3. Build leakage-safe validation.
4. Train and compare one stronger model.
5. Package preprocessing and model together.
6. Serve predictions with FastAPI.
7. Add tests, logging, model metadata, and Docker deployment.

## Acceptance criteria
- Test data is isolated from model selection.
- Baseline and final metrics are reported.
- API validates input and returns a version identifier.
- Preprocessing is identical in training and inference.
- Model limitations and intended use are documented.

## Evaluation
Choose metrics based on the decision: MAE/RMSE for continuous error, precision/recall and PR-AUC for rare events, calibration for risk scores. Explain the operational cost of errors.
