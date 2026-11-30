"""Small, reproducible regression baseline lab using synthetic data."""
from __future__ import annotations

import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split


def main() -> None:
    rng = np.random.default_rng(42)
    x = rng.uniform(0, 100, size=(500, 3))
    noise = rng.normal(0, 8, size=500)
    y = 12 + 2.5 * x[:, 0] - 0.8 * x[:, 1] + 1.2 * x[:, 2] + noise
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )
    models = {
        "mean_baseline": DummyRegressor(strategy="mean"),
        "linear_regression": LinearRegression(),
    }
    for name, model in models.items():
        model.fit(x_train, y_train)
        prediction = model.predict(x_test)
        rmse = mean_squared_error(y_test, prediction) ** 0.5
        print(f"{name}: MAE={mean_absolute_error(y_test, prediction):.3f}, RMSE={rmse:.3f}")


if __name__ == "__main__":
    main()
