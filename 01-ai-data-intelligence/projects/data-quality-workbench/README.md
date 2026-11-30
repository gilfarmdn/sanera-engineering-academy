# Project — Data Quality & Analytics Workbench

## Status
**Runnable MVP v0.1:** CSV profiling, JSON quality report, conservative cleaning, CLI, synthetic sample data, and unit tests.

## Features
- Inspect row/column counts and duplicate rows.
- Per-column dtype, missing count/percentage, unique count, and duplicate-value count.
- Numeric min/max/mean.
- Optional string trimming and duplicate-row removal.
- Preserve the original input; never impute missing values silently.

## Run locally
From this directory:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
dq-workbench sample_data/messy_sales.csv --report outputs/quality-report.json --cleaned outputs/cleaned.csv
pytest
```

Alternative:

```bash
PYTHONPATH=src python -m data_quality_workbench.cli sample_data/messy_sales.csv --report outputs/report.json
```

## Important behavior
Cleaning is deliberately conservative. It trims string whitespace and optionally removes exact duplicate rows. It does not infer business rules, convert dates, remove outliers, or fill missing values. Those decisions need explicit domain rules and must be recorded.

## Next milestones
1. Configurable schema and range validation.
2. Date parsing with invalid-value report.
3. HTML report and small Streamlit UI.
4. Pandera/Great Expectations adapter.
5. Dataset fingerprint and reproducible cleaning configuration.

## Sample data
`sample_data/messy_sales.csv` is synthetic and contains intentional quality issues. It is not real customer data.
