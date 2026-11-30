# Experiments

Use this directory for narrow, reproducible investigations.

## Implemented
- [01 — Conservative Data Cleaning](01-data-quality-rules/README.md): compare raw and cleaned profiles; identify what still requires domain judgment.

## Suggested next experiments
- [ ] Baseline versus candidate model under time-aware split.
- [ ] Rolling anomaly detector: false-positive review and threshold sensitivity.
- [ ] Keyword versus embedding retrieval: precision@k and recall@k.
- [ ] Model serving latency: batch size, cold start, and memory.

## Rules
State one hypothesis, record data provenance/license/version, define baseline and metric, preserve a final holdout, capture environment/parameters, and document the conclusion. Use [experiment template](../templates/EXPERIMENT.md).
