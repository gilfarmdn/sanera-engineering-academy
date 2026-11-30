# Practice Lab — AI & Data Intelligence

Practice should answer a specific question. Avoid completing courses or notebooks without producing an artifact.

## Dataset hubs
- [Kaggle Datasets](https://www.kaggle.com/datasets) — broad tabular, image, and time-series datasets.
- [UCI Machine Learning Repository](https://archive.ics.uci.edu/) — classic ML datasets with descriptions.
- [Hugging Face Datasets](https://huggingface.co/datasets) — NLP, audio, image, and multimodal data.
- [Google Dataset Search](https://datasetsearch.research.google.com/) — discovery across publishers.
- [World Bank Open Data](https://data.worldbank.org/) — economic and development indicators.
- [Our World in Data](https://ourworldindata.org/) — curated global datasets and source notes.
- [OpenML](https://www.openml.org/) — benchmark datasets and tasks.
- [NASA Earthdata](https://www.earthdata.nasa.gov/) — Earth observation data relevant to geospatial and environmental AI.

Always inspect license, collection method, sampling, time coverage, missingness, and whether the data can legally be redistributed.

## Practice platforms
- [Kaggle Learn](https://www.kaggle.com/learn) — short guided exercises.
- [DrivenData competitions](https://www.drivendata.org/competitions/) — socially relevant prediction problems.
- [Zindi](https://zindi.africa/) — applied ML challenges, including African and emerging-market contexts.
- [Hugging Face Spaces](https://huggingface.co/spaces) — inspect and prototype ML demos.
- [Google Colab](https://colab.research.google.com/) — hosted notebook runtime.
- [Papers with Code](https://paperswithcode.com/) — benchmark/task exploration.

## Lab 01 — Data quality audit
**Input:** a messy CSV with missing values, duplicates, mixed units, and inconsistent categories.

**Tasks**
1. Inspect schema and inferred types.
2. Report nulls, duplicates, outliers, and invalid categories.
3. Check ranges and cross-column constraints.
4. Propose fixes without silently overwriting raw data.
5. Export a cleaned dataset and machine-readable quality report.

**Deliverable:** notebook or script, quality report, assumptions, and before/after summary.

## Lab 02 — Prediction baseline
**Input:** a tabular dataset with a clear target variable.

**Tasks**
1. Define the prediction moment: what information is available at inference time?
2. Create a naive baseline.
3. Split data without leakage (time split for future prediction; group split when entities repeat).
4. Train one interpretable model.
5. Compare metrics and inspect residuals or confusion matrix.

**Deliverable:** reproducible pipeline and evaluation note.

## Lab 03 — Imbalanced classification
**Input:** rare-event or fraud-like data.

**Tasks:** inspect prevalence, use stratified/group-aware split as appropriate, compare precision/recall/F1/PR-AUC, tune threshold to the operational cost, and inspect false positives/negatives.

**Deliverable:** threshold recommendation with explicit trade-offs.

## Lab 04 — Time-series anomaly detection
**Input:** timestamped sensor, energy, or transaction observations.

**Tasks:** validate time order and sampling intervals, plot trend/seasonality, create simple statistical thresholds, compare with an unsupervised method, and investigate flagged windows.

**Deliverable:** anomaly report with false-alarm examples. Do not equate statistical outliers with actual faults without validation.

## Lab 05 — Semantic search
**Input:** 30–200 public or synthetic documents.

**Tasks:** chunk documents, build keyword baseline, add embeddings, compare top-k retrieval, inspect failure cases, and optionally add reranking.

**Deliverable:** small search demo and relevance evaluation set.

## Lab 06 — RAG evaluation
**Input:** documents and questions with known supporting passages.

**Tasks:** evaluate retrieval separately from answer generation, require citations/evidence, include unanswerable questions, and test prompt injection inside retrieved content.

**Deliverable:** evaluation table covering retrieval relevance, answer correctness, evidence support, abstention, latency, and cost.

## Lab 07 — Model serving
Package one trained model behind an API. Include schema validation, deterministic preprocessing, tests, health endpoint, Dockerfile, and example requests.

**Deliverable:** reproducible local deployment and API contract.

## Lab 08 — Data pipeline
Build an ingestion → validation → transformation → storage workflow. Make it idempotent, log failures, and support replay/backfill.

**Deliverable:** pipeline diagram, data contract, tests, and runbook.

## Experiment hygiene
- Fix random seeds when meaningful, but do not claim that a seed guarantees full determinism.
- Record dataset version and split strategy.
- Keep raw data immutable.
- Never commit credentials, private data, or large restricted datasets.
- Separate exploration from production code.
