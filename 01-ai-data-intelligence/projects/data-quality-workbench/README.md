# Project — Data Quality & Analytics Workbench

## Status
**Runnable MVP v0.4:** CSV profiling, configurable schema validation, distribution and cardinality profiling, correlation screening, IQR/Z-score outlier detection, date anomaly checks, explicit cleaning pipeline, JSON report, and standalone HTML dashboard.

## Learning outcomes
- Data profiling and data contracts.
- Descriptive statistics, distribution shape, and correlation analysis.
- Cardinality diagnostics and data-model design signals.
- Statistical anomaly detection and its limitations.
- Date parsing with explicit formats and temporal business rules.
- Configuration-driven data transformations, CLI design, and automated testing.

## Features
- Basic dataset and per-column profiling: missingness, cardinality, duplicates, numeric min/max/mean.
- Deep numeric profiling: mean, median, standard deviation, variance, skewness, quantiles, zero/negative counts, and constant-column detection.
- Categorical profiling: sample count, unique ratio, constant-column detection, and top values for low-cardinality columns.
- High-cardinality warnings and strong pairwise numeric correlation screening.
- Schema validation: required columns, nullability, types, uniqueness, allowed values, ranges, regex, and date formats.
- Outlier detection using IQR or Z-score per configured numeric column.
- Date anomaly detection: invalid date strings, dates after today, and dates before a configured minimum.
- Explicit cleaning operations: trim strings, replace configured values, fill explicitly configured nulls, and drop duplicate rows.
- JSON report and dependency-free HTML dashboard.
- Input DataFrame is not mutated by profiling, analysis, or cleaning functions.

## Run locally — Windows PowerShell
Run these commands from this project directory:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\dq-workbench.exe sample_data\messy_sales.csv --schema sample_data\sales_schema.json --analysis-config sample_data\analysis_config.json --report outputs\quality-report.json --html outputs\quality-dashboard.html --cleaned outputs\cleaned.csv
.\.venv\Scripts\python.exe -m pytest -q
```

If the virtual environment already exists, skip the venv creation command. Re-run the editable install after pulling changes to project metadata.

Open `outputs\quality-dashboard.html` in a browser to inspect the report. The JSON report now includes a `deep_profile` section.

## Understanding deep profiling

### Numeric columns
The profiler reports mean, median, standard deviation, variance, skewness, 25th/50th/75th/90th/95th percentiles, zero count, negative count, and whether the column is constant.

### Categorical and identifier-like columns
The profiler reports unique count and unique ratio. It flags high-cardinality columns using a default unique ratio of 0.80. Top values are included only when a column has 50 or fewer distinct non-null values, to avoid generating long frequency lists for identifier-like columns.

### Correlation screening
The profiler reports numeric column pairs whose absolute Pearson correlation is at least 0.85, using at least three complete paired observations. Correlation is a screening signal, not evidence of causation. Correlation can also be misleading when data is time-dependent, non-linear, or affected by outliers.

### Alerts
- `constant_numeric_column`: numeric values do not vary.
- `constant_categorical_column`: one non-null category is present.
- `high_cardinality_column`: distinct values make up a large share of observations.

These are investigation prompts, not automatic errors. For example, a high-cardinality column may be a perfectly valid transaction ID.

## Configuration
The `sample_data/analysis_config.json` file controls anomaly analysis and cleaning. Example:

```json
{
  "outliers": {
    "columns": {
      "quantity": {"method": "iqr", "factor": 1.5, "min_samples": 4},
      "unit_price": {"method": "zscore", "threshold": 3.0, "min_samples": 5}
    }
  },
  "dates": {
    "columns": {
      "order_date": {
        "format": "%Y-%m-%d",
        "not_after": "today",
        "not_before": "2020-01-01"
      }
    }
  },
  "cleaning": {
    "trim_strings": true,
    "drop_duplicate_rows": false,
    "replace_values": {"region": {"N": "North"}},
    "fill_nulls": {}
  }
}
```

### Outlier rules
- `method`: `iqr` or `zscore`.
- `factor`: IQR multiplier; defaults to 1.5.
- `threshold`: absolute Z-score threshold; defaults to 3.0.
- `min_samples`: minimum numeric observations; defaults to 4.

Outlier thresholds are statistical signals, not proof of bad data. A legitimate high-value transaction can be an outlier. Review domain context before removal.

### Date rules
- `format`: explicit Python datetime format, recommended to avoid ambiguous parsing.
- `not_after: "today"`: flag future dates relative to the machine's local date.
- `not_before`: flag dates earlier than a configured ISO date.

Date parsing uses pandas `to_datetime` with `errors="coerce"`, so invalid values become detectable `NaT` results rather than stopping the entire analysis. See the [pandas datetime documentation](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html).

### Cleaning operations
- `trim_strings`: trim surrounding whitespace.
- `replace_values`: exact per-column replacements.
- `fill_nulls`: explicit per-column null replacements. No imputation is inferred.
- `drop_duplicate_rows`: remove exact duplicate rows.

Only configured operations are applied. The original input file is never overwritten; specify a separate `--cleaned` output path.

## Outputs
- `quality-report.json`: basic profile, deep profile, optional schema validation, analysis findings, and cleaning action counts.
- `quality-dashboard.html`: standalone browser report.
- `cleaned.csv`: optional cleaned copy.

## Exit behavior
Use `--fail-on-validation-errors` to return exit code 1 when schema validation finds violations. Statistical analysis findings are reported separately and do not automatically fail the process.

## Limitations and next engineering tasks
- Pearson correlation detects linear relationships only; it does not imply causation.
- IQR and Z-score are univariate methods; they do not detect multivariate anomalies.
- Deep profiling is in-memory and may be expensive for very wide or large datasets.
- The HTML dashboard is a static report, not a hosted web application.
- Date rules are simple column-level checks; they do not yet model business calendars or time zones.
- Large-file streaming and chunked processing are not implemented.
- Reports can contain category labels and data values; review them before sharing externally.
- Review all proposed cleaning actions before using the output in production.
