# Practice Lab — AI & Data Intelligence

Practice should answer a specific engineering question and produce a runnable artifact.

## Dataset hubs
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [UCI ML Repository](https://archive.ics.uci.edu/)
- [Hugging Face Datasets](https://huggingface.co/datasets)
- [World Bank Open Data](https://data.worldbank.org/)
- [Our World in Data](https://ourworldindata.org/)
- [OpenML](https://www.openml.org/)
- [NASA Earthdata](https://www.earthdata.nasa.gov/)

Inspect license, collection method, sampling, time coverage, missingness, and redistribution permissions before use.

## Practice platforms
[Kaggle Learn](https://www.kaggle.com/learn) · [DrivenData](https://www.drivendata.org/competitions/) · [Zindi](https://zindi.africa/) · [Google Colab](https://colab.research.google.com/) · [Papers with Code](https://paperswithcode.com/)

## Executable labs in this repository
1. **Data quality audit:** [Data Quality Workbench](../projects/data-quality-workbench/README.md) profiles CSVs, writes JSON reports, and optionally exports a conservative cleaned file.
2. **Prediction baseline:** [baseline_regression.py](labs/prediction_baseline/baseline_regression.py) compares a mean predictor with linear regression on deterministic synthetic data.
3. **Time-series anomaly detection:** [time_series_anomaly.py](labs/time_series_anomaly.py) injects anomalies and tests a rolling robust baseline.
4. **Semantic search:** [lab brief](labs/semantic_search/README.md) defines a keyword-versus-embedding retrieval experiment.

Install dependencies for labs:
```bash
pip install -r labs/requirements.txt
python labs/prediction_baseline/baseline_regression.py
python labs/time_series_anomaly.py
```

## Experiment hygiene
Keep raw data immutable, record dataset version and split strategy, preserve a final holdout, and never commit credentials, private data, or restricted datasets.
