"""Train a reproducible synthetic operations-risk model and save its artifact."""
from pathlib import Path
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).parent


def main() -> None:
    rng = np.random.default_rng(17)
    x = rng.normal(size=(1200, 4))
    score = 1.2 * x[:, 0] - 0.9 * x[:, 1] + 0.6 * x[:, 2] + rng.normal(0, 0.8, 1200)
    y = (score > 0.8).astype(int)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.25, random_state=17, stratify=y
    )
    model = make_pipeline(StandardScaler(), RandomForestClassifier(
        n_estimators=200, random_state=17, class_weight="balanced"
    ))
    model.fit(x_train, y_train)
    probabilities = model.predict_proba(x_test)[:, 1]
    print(classification_report(y_test, model.predict(x_test), zero_division=0))
    print(f"ROC-AUC: {roc_auc_score(y_test, probabilities):.3f}")
    artifact = ROOT / "model.joblib"
    joblib.dump({"model": model, "features": ["load", "temperature", "vibration", "latency"]}, artifact)
    print(f"Saved: {artifact}")


if __name__ == "__main__":
    main()
