# 01 — AI & Data Intelligence

A practical engineering track for turning raw data into reliable analytics, predictive systems, AI-assisted workflows, and production services.

> Learn each technique by solving a measurable problem. A notebook is an experiment; a project is a reproducible system.

## What this pillar covers

| Domain | Engineering capability | Typical output |
|---|---|---|
| Data foundations | Data ingestion, validation, cleaning, SQL, exploratory analysis | Trusted dataset and data-quality report |
| Analytics & statistics | Descriptive/inferential statistics, experimentation, visualization | Decision-ready analysis |
| Data engineering | Batch/stream pipelines, orchestration, warehouses, data contracts | Reproducible data pipeline |
| Classical ML | Regression, classification, clustering, ranking, anomaly detection | Evaluated baseline model |
| Deep learning | Neural networks, optimization, transfer learning | Task-specific model |
| NLP & LLM systems | Embeddings, retrieval, RAG, evaluation, tool use | Grounded language application |
| Computer vision | Image classification, detection, segmentation, OCR | Vision inference service |
| Time series | Forecasting, decomposition, anomaly detection | Forecast and alert workflow |
| MLOps & AI engineering | Experiment tracking, serving, monitoring, versioning | Operable model/API |

## Start with a problem, not a model

Recommended first cases:

1. **Data quality investigation** — find missing, duplicated, invalid, and inconsistent records.
2. **Operational forecasting** — predict demand, energy generation, or water usage and beat a naive baseline.
3. **Sensor anomaly detection** — detect faulty readings and unusual behavior.
4. **Document intelligence** — extract, index, retrieve, and answer questions with evidence.
5. **Model-to-production** — package a model behind an API, test it, monitor it, and document rollback.

## Runnable starter implementations\n\n- [Data Quality Workbench](projects/data-quality-workbench/README.md) — CSV profiler, JSON report, cleaning CLI, and tests.\n- [Predictive Operations API](projects/predictive-operations-api/README.md) — synthetic model training and FastAPI inference.\n- [Time-Series Intelligence](projects/time-series-intelligence/README.md) — seasonal-naive and anomaly starter.\n- [AI Data Platform](projects/ai-data-platform/README.md) — idempotent local CSV-to-SQLite pipeline.\n\nThese are learning implementations, not production-ready services. Run the documented tests and adapt them to validated datasets before operational use.\n\n## Repository map

- [references/](references/README.md) — curated official documentation, books, courses, and standards.
- [practice/](practice/README.md) — datasets, challenge platforms, experiment briefs, and lab exercises.
- [projects/](projects/README.md) — buildable engineering projects with explicit scope and acceptance criteria.
- [case-studies/](case-studies/README.md) — real-world problem patterns, design trade-offs, and evaluation questions.
- [experiments/](experiments/README.md) — small, focused experiments; use Jupyter only where it helps exploration.
- [templates/](templates/README.md) — reusable experiment, dataset, model card, and evaluation templates.

## Recommended technical workflow

1. Define the user decision or workflow to improve.
2. Identify the target variable, data source, and data permissions.
3. Establish a simple rule-based or statistical baseline.
4. Split data according to the real deployment setting; prevent leakage.
5. Train only models justified by the baseline and available data.
6. Evaluate on held-out data and inspect failure slices.
7. Package the result behind a reproducible interface.
8. Monitor data quality, model behavior, latency, and cost.

## Quality gates

- [ ] Problem statement and measurable success criteria exist.
- [ ] Dataset provenance, license, schema, and limitations are documented.
- [ ] Baseline is measured before model complexity is added.
- [ ] Train/validation/test split matches the intended use.
- [ ] Metrics are appropriate to the task and class balance.
- [ ] Error analysis includes meaningful slices and edge cases.
- [ ] Inference can be reproduced from documented steps.
- [ ] Privacy, security, model limitations, and operational risks are stated.

## Suggested stack (choose only what the case needs)

- **Analysis:** Python, Jupyter, Pandas, NumPy, Matplotlib, SQL.
- **ML:** scikit-learn, XGBoost/LightGBM, PyTorch.
- **LLM/NLP:** Hugging Face, sentence-transformers, provider/local model APIs, retrieval libraries.
- **Data systems:** PostgreSQL, object storage, dbt, Airflow/Prefect, Kafka when streaming is justified.
- **Serving & operations:** FastAPI, Docker, MLflow, Prometheus/Grafana.

Do not adopt the entire stack for every project. Prefer the smallest reliable toolchain.

## Cross-domain connections

- Smart agriculture: sensor data, irrigation demand, crop/field indicators.
- Renewable energy: generation forecasting and anomaly detection.
- Geospatial digital twin: spatial feature engineering and satellite-derived indicators.
- Document workflows: OCR, extraction, retrieval, and human review.

See [cross-domain projects](../06-cross-domain-projects/README.md).

## How to use Jupyter

Use notebooks for exploration, visualization, and short experiments. When an experiment becomes part of a product, move reusable logic into tested Python modules and make the pipeline executable without manual notebook steps.

## Core books — consult selectively

- *Designing Machine Learning Systems* — Chip Huyen.
- *Fundamentals of Data Engineering* — Joe Reis and Matt Housley.
- *Hands-On Machine Learning* — Aurélien Géron.
- *An Introduction to Statistical Learning* — James, Witten, Hastie, Tibshirani, and Taylor.
- *Build a Large Language Model (From Scratch)* — Sebastian Raschka.
