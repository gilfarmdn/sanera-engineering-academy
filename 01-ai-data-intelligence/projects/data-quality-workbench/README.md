# Project — Data Quality & Analytics Workbench

## Status
**Runnable MVP v0.2:** CSV profiling, configurable schema validation, JSON reports, conservative cleaning, CLI, synthetic data, and unit tests.

## What this project teaches
- Data profiling: understand shape, missingness, cardinality, duplicate rows, and numeric distributions.
- Data contracts: define required columns and expected data rules outside application code.
- Validation engineering: produce actionable, row-level issues rather than silently changing source data.
- CLI design, automated testing, and reproducible data processing.

## Features
- Inspect row/column counts and duplicate rows.
- Per-column dtype, missing count/percentage, unique count, and duplicate-value count.
- Numeric min/max/mean.
- Validate required columns, nullability, types, unique values, allowed values, numeric ranges, and regular expressions.
- Validate dates against an explicit Python strftime format.
- Optional string trimming and duplicate-row removal.
- Preserve the original input; never impute missing values.

## Run locally (Windows PowerShell)
From this directory:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\dq-workbench.exe sample_data\messy_sales.csv --schema sample_data\sales_schema.json --report outputs\quality-report.json --cleaned outputs\cleaned.csv
.\.venv\Scripts\python.exe -m pytest -q
```

If the virtual environment already exists, do not create it again. Re-run the install command after pulling changes that modify project dependencies or metadata.

## Schema configuration
The schema is a JSON file. Example:

```json
{
  "dataset": "sales",
  "columns": {
    "order_id": {
      "type": "string",
      "required": true,
      "nullable": false,
      "unique": true,
      "regex": "^ORD-[0-9]{4}$"
    },
    "quantity": {
      "type": "integer",
      "nullable": false,
      "min": 1,
      "max": 10000
    },
    "order_date": {
      "type": "date",
      "format": "%Y-%m-%d"
    }
  }
}
```

Supported types: `string`, `integer`, `number`, `boolean`, and `date`.

Rules:
- `required`: the column must exist (defaults to true).
- `nullable`: empty cells are allowed (defaults to true).
- `unique`: non-empty values must be unique.
- `allowed`: restrict values to a JSON array.
- `min` / `max`: numeric inclusive bounds.
- `regex`: full-string regular-expression match.
- `format`: required for date columns and uses Python `datetime.strptime` format tokens.

The report uses CSV line numbers: line 1 is the header and the first data record is line 2. Validation reports problems; it does not repair them automatically. Review domain rules before cleaning production data.

## Output
The JSON report contains:
- `profile`: dataset and column statistics.
- `validation`: validity flag, issue count, counts by issue code, and row-level issue details (when `--schema` is supplied).

Use `--fail-on-validation-errors` in CI or scripts to return exit code 1 when the dataset violates its schema. Without this flag, the report is still generated and the command exits normally.

## Important behavior and limitations
Cleaning is deliberately conservative. It trims string whitespace and optionally removes exact duplicate rows. It does not infer business rules, convert dates, remove outliers, or fill missing values. Date validation checks the configured format and calendar validity. CSV values are parsed by pandas before validation, so type checks operate on parsed values.

## Sample data
`sample_data/messy_sales.csv` is synthetic and contains intentional quality issues. It is not real customer data.
