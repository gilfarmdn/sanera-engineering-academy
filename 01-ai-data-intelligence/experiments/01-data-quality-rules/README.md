# Experiment 01 — Conservative Data Cleaning

## Question
How much do whitespace normalization and exact duplicate removal improve basic data quality, and what issues remain for domain review?

## Run
Install the Data Quality Workbench in editable mode, then:

```bash
python run_experiment.py
```

The script writes `results.json` beside itself. Review the remaining missing values, negative quantity, and invalid date; these require explicit domain rules rather than automatic guesses.

## Hypothesis
Mechanical cleanup should reduce duplicate rows and normalize string values, but should not silently decide how to repair semantically invalid records.
