# Project — AI Data Platform

## Status
Runnable local pipeline: CSV schema checks, staging table, idempotent SQLite upsert by `record_id`, and row-count output.

## Run
```bash
python -m venv .venv
# activate the environment
pip install -r requirements.txt
python pipeline.py sample_data/observations.csv --database outputs/warehouse.sqlite
```

Run the same command twice to inspect idempotent behavior. Existing record IDs are updated rather than duplicated.

## Tests
```bash
pip install pytest
pytest
```

## Scope and limitations
This is a local learning pipeline, not a production warehouse. It assumes a stable record_id and flat CSV schema. Values are stored as SQLite TEXT in this starter implementation. It does not yet implement schema evolution, concurrent writers, lineage, orchestration, or production-grade type preservation.

## Next
Add explicit schema contracts, batch IDs, source checksums, structured logs, retry/backfill, type mapping, and orchestration only when required. Consider PostgreSQL/dbt/Prefect after the local workflow is reliable.
