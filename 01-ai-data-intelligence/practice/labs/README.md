# Practice Labs — Starter Code

The first executable lab uses the Data Quality Workbench project as a reusable library.

## Lab 01 — Audit a messy CSV

```bash
cd ../../projects/data-quality-workbench
python -m pip install -e ".[dev]"
dq-workbench sample_data/messy_sales.csv --report outputs/lab01-report.json --cleaned outputs/lab01-cleaned.csv
pytest
```

Inspect the JSON report. Identify which findings are mechanical (duplicates, missingness) and which require domain decisions (negative quantity, invalid date, implausible price).

## Lab 02 — Prediction baseline
Starter script: [baseline_regression.py](prediction_baseline/baseline_regression.py). Run it after installing scikit-learn and inspect baseline MAE/RMSE. It generates deterministic synthetic data so the lab is reproducible without downloading a dataset.
