# Project — AI Data Platform

## Goal
Create a compact, reproducible data platform that prepares trusted data for analytics and ML.

## MVP architecture
Source files/API → raw landing zone → schema and quality validation → transformations → analytical database → documented dataset.

## Suggested stack
Python, PostgreSQL or DuckDB, dbt, Prefect or Airflow, object storage, Docker, and Great Expectations/Pandera. Select a small subset first.

## Milestones
1. Ingest one source incrementally.
2. Preserve raw input and source metadata.
3. Define schemas and data contracts.
4. Build idempotent transformations.
5. Add quality tests and failure handling.
6. Document lineage and backfill procedure.
7. Publish a curated dataset for one ML or analytics case.

## Acceptance criteria
- Re-running a batch does not duplicate records.
- Failed batches are visible and recoverable.
- Schema changes are detected.
- Data lineage and freshness are inspectable.
- A new developer can reproduce the pipeline locally.

## Stretch
Add streaming ingestion only when latency requirements justify it; do not add Kafka by default.
