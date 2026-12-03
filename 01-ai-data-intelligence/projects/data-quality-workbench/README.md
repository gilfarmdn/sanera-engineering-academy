# Project — Data Quality & Analytics Workbench

## Status
**Runnable MVP v0.5:** CSV and PostgreSQL ingestion, deep numeric/categorical profiling, schema validation, correlation screening, IQR/Z-score outlier analysis, date anomaly checks, explicit cleaning, JSON report, and standalone HTML dashboard.

## Learning outcomes
- Data profiling and data contracts.
- PostgreSQL connectivity, schemas, tables, and read-only transactions.
- Descriptive statistics, distribution shape, and correlation analysis.
- Cardinality diagnostics and data-model design signals.
- Statistical anomaly detection and its limitations.
- Configuration-driven data transformations, CLI design, and automated testing.

## Features
- Read data from CSV or a PostgreSQL table.
- PostgreSQL connection URL is read from an environment variable; it is not accepted as a command-line password.
- PostgreSQL reads use a read-only transaction and safely quoted schema/table identifiers.
- PostgreSQL reads are capped by a configurable row limit (default: 10,000).
- Basic and deep profiling: missingness, duplicates, numeric distribution, category frequencies, cardinality, and strong correlations.
- Schema validation: required columns, nullability, types, uniqueness, allowed values, ranges, regex, and date formats.
- Outlier detection using IQR or Z-score per configured numeric column.
- Date anomaly detection: invalid date strings, dates after today, and dates before a configured minimum.
- Explicit cleaning operations: trim strings, replace configured values, fill explicitly configured nulls, and drop duplicate rows.
- JSON report and dependency-free HTML dashboard.
- Original source data is never updated by the PostgreSQL ingestion flow.

## Install — Windows PowerShell

From this project directory:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev,postgres]"
```

If the virtual environment already exists, skip its creation. For CSV-only use, install `.[dev]` instead; PostgreSQL support is optional.

## Run with CSV

```powershell
.\.venv\Scripts\dq-workbench.exe sample_data\messy_sales.csv --schema sample_data\sales_schema.json --analysis-config sample_data\analysis_config.json --report outputs\quality-report.json --html outputs\quality-dashboard.html --cleaned outputs\cleaned.csv
```

## Run with PostgreSQL

### 1. Prepare a database and table

For example, in a PostgreSQL database, create a small practice table:

```sql
CREATE TABLE public.sales_demo (
    sale_id INTEGER PRIMARY KEY,
    region TEXT,
    quantity INTEGER,
    unit_price NUMERIC(10, 2),
    order_date DATE
);

INSERT INTO public.sales_demo
    (sale_id, region, quantity, unit_price, order_date)
VALUES
    (1, 'East', 3, 12.50, '2026-01-10'),
    (2, 'West', 5, 18.00, '2026-01-11'),
    (3, 'East', 2, 12.50, '2026-01-12'),
    (4, 'North', 8, 24.00, '2026-01-13');
```

Use a dedicated database account with only the SELECT permission needed for the target table. The application also marks its transaction read-only; both controls should be used together.

### 2. Set the connection URL

Set the URL in the current PowerShell session. Replace the example values with your own database details:

```powershell
$env:DQW_POSTGRESQL_URL = "postgresql://dqw_reader:YOUR_PASSWORD@localhost:5432/your_database"
```

Do not commit credentials to GitHub or paste a real password into source code. For a remote database, use TLS according to your provider's connection instructions.

### 3. Run profiling

```powershell
.\.venv\Scripts\dq-workbench.exe --postgresql-table public.sales_demo --postgresql-sample-rows 10000 --report outputs\postgres-quality-report.json --html outputs\postgres-quality-dashboard.html
```

Open the HTML report:

```powershell
Start-Process .\outputs\postgres-quality-dashboard.html
```

The connection variable can be customized:

```powershell
$env:SANERA_DB_URL = "postgresql://dqw_reader:YOUR_PASSWORD@localhost:5432/your_database"
.\.venv\Scripts\dq-workbench.exe --postgresql-table public.sales_demo --postgresql-env SANERA_DB_URL
```

### 4. Combine PostgreSQL with schema and anomaly rules

```powershell
.\.venv\Scripts\dq-workbench.exe --postgresql-table public.sales_demo --schema sample_data\sales_schema.json --analysis-config sample_data\analysis_config.json --report outputs\postgres-quality-report.json --html outputs\postgres-quality-dashboard.html --cleaned outputs\postgres-cleaned.csv
```

The optional `--cleaned` output is a separate CSV file. It does not write changes back to PostgreSQL.

## PostgreSQL behavior and safety

- Table names must be fully qualified as `schema.table`, for example `public.sales_demo`.
- The sample limit defaults to 10,000 rows and can be changed with `--postgresql-sample-rows`.
- The query uses `LIMIT` without `ORDER BY`; PostgreSQL does not guarantee which rows are returned. Use a stable, representative table or create a deterministic view for repeatable sampling.
- The loader issues `SET TRANSACTION READ ONLY` before reading.
- Schema and table identifiers are passed through psycopg's identifier-quoting API, not interpolated as raw SQL.
- Use a database role with SELECT-only privileges. A read-only transaction is an additional guard, not a substitute for least-privilege permissions.
- Large tables are not fully scanned. The profile describes the rows loaded, not necessarily the entire database table.
- The current release reads one table at a time; joins, custom SQL, SSL configuration flags, and database write-back are not implemented.

## Understanding deep profiling

### Numeric columns
The profiler reports mean, median, standard deviation, variance, skewness, 25th/50th/75th/90th/95th percentiles, zero count, negative count, and whether the column is constant.

### Categorical and identifier-like columns
The profiler reports unique count and unique ratio. It flags high-cardinality columns using a default unique ratio of 0.80. Top values are included only when a column has 50 or fewer distinct non-null values, to avoid generating long frequency lists for identifier-like columns.

### Correlation screening
The profiler reports numeric column pairs whose absolute Pearson correlation is at least 0.85, using at least three complete paired observations. Correlation is a screening signal, not evidence of causation.

### Alerts
- `constant_numeric_column`: numeric values do not vary.
- `constant_categorical_column`: one non-null category is present.
- `high_cardinality_column`: distinct values make up a large share of observations.

These are investigation prompts, not automatic errors. For example, a high-cardinality column may be a perfectly valid transaction ID.

## Configuration

The `sample_data/analysis_config.json` file controls anomaly analysis and cleaning. It can be used with CSV or PostgreSQL input. It supports configured IQR/Z-score rules, date rules, and explicit cleaning operations.

- `method`: `iqr` or `zscore`.
- `factor`: IQR multiplier; defaults to 1.5.
- `threshold`: absolute Z-score threshold; defaults to 3.0.
- `format`: explicit date format, recommended to avoid ambiguous parsing.
- `not_after: "today"`: flag future dates relative to the machine's local date.
- `not_before`: flag dates earlier than a configured ISO date.
- `trim_strings`, `replace_values`, `fill_nulls`, `drop_duplicate_rows`: explicit cleaning options.

No imputation is inferred. Review proposed cleaning actions before using the output in production.

## Outputs
- `quality-report.json`: source metadata, basic/deep profile, optional schema validation, analysis findings, and cleaning action counts.
- `quality-dashboard.html`: standalone browser report.
- `cleaned.csv`: optional cleaned copy; never written back to the database.

## Exit behavior
Use `--fail-on-validation-errors` to return exit code 1 when schema validation finds violations. Statistical analysis findings are reported separately and do not automatically fail the process.

## Limitations and next engineering tasks
- PostgreSQL profiling is sample-based and not a full-table scan.
- Without a deterministic ordering, a limited sample can vary between runs.
- Pearson correlation detects linear relationships only; it does not imply causation.
- IQR and Z-score are univariate methods; they do not detect multivariate anomalies.
- Deep profiling is in-memory and may be expensive for very wide datasets.
- The HTML dashboard is a static report, not a hosted web application.
- Date rules do not yet model business calendars or time zones.
- PostgreSQL write-back, joins, query builder, incremental monitoring, and large-table streaming are not implemented.
- Reports can contain category labels and data values; review them before sharing externally.
