# Project — Data Quality & Analytics Workbench

## Goal
Build a small application that profiles datasets and helps an analyst detect data-quality problems before downstream reporting or ML.

## MVP features
- Upload CSV or load a local sample.
- Infer schema and summarize columns.
- Detect nulls, duplicates, invalid values, and suspicious distributions.
- Allow explicit cleaning rules.
- Export a cleaned file and JSON/HTML report.

## Suggested implementation
Python, Pandas, Pydantic, DuckDB or SQLite, and Streamlit or a small FastAPI frontend.

## Milestones
1. CLI profiler for one CSV.
2. Reusable validation rules and unit tests.
3. HTML or JSON report.
4. Minimal upload interface.
5. Save a reproducible cleaning configuration.

## Acceptance criteria
- Raw input remains unchanged.
- Every cleaning action is recorded.
- Same input and configuration produce the same output.
- Invalid files fail with useful error messages.
- Report includes row counts before/after and per-column findings.

## Stretch
Add Great Expectations or Pandera, dataset versioning, and scheduled quality checks.
