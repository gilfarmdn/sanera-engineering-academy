"""Read-only PostgreSQL table ingestion for profiling."""
from __future__ import annotations

import os
from decimal import Decimal
from typing import Any

import pandas as pd


def parse_table_identifier(value: str) -> tuple[str, str]:
    """Require an explicit schema.table identifier."""
    parts = value.split(".")
    if len(parts) != 2 or not all(part.strip() for part in parts):
        raise ValueError("PostgreSQL table must use schema.table format, e.g. public.sales.")
    schema, table = (part.strip() for part in parts)
    if schema != schema.strip('"') or table != table.strip('"'):
        raise ValueError("Do not include SQL quotes in schema.table; identifiers are quoted safely.")
    return schema, table


def load_postgresql_table(
    *,
    table: str,
    connection_env: str = "DQW_POSTGRESQL_URL",
    sample_rows: int = 10_000,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Read at most sample_rows from a PostgreSQL table in a read-only transaction.

    Connection details are read from an environment variable, never from a CLI
    password argument. The table identifier is composed with psycopg Identifier
    objects so user input cannot become executable SQL.
    """
    if sample_rows < 1:
        raise ValueError("sample_rows must be at least 1.")
    if not connection_env.isidentifier():
        raise ValueError("connection_env must be a valid environment variable name.")

    conninfo = os.environ.get(connection_env)
    if not conninfo:
        raise RuntimeError(
            f"Environment variable {connection_env} is not set. "
            "Set it to a PostgreSQL connection URL before running the command."
        )

    schema, table_name = parse_table_identifier(table)
    try:
        import psycopg
        from psycopg import sql
    except ImportError as exc:
        raise RuntimeError(
            "PostgreSQL support is optional. Install it with: "
            "python -m pip install -e '.[postgres]'"
        ) from exc

    statement = sql.SQL("SELECT * FROM {}.{} LIMIT %s").format(
        sql.Identifier(schema),
        sql.Identifier(table_name),
    )
    try:
        with psycopg.connect(conninfo) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SET TRANSACTION READ ONLY")
                cursor.execute(statement, (sample_rows,))
                records = cursor.fetchall()
                columns = [item.name for item in cursor.description]
    except psycopg.Error as exc:
        raise RuntimeError(f"PostgreSQL read failed: {exc}") from exc

    # psycopg returns PostgreSQL NUMERIC values as Decimal objects. Convert
    # those values to floats so Pandas recognizes the columns as numeric for
    # statistical profiling; source rows in PostgreSQL remain untouched.
    normalized_records = [
        tuple(float(value) if isinstance(value, Decimal) else value for value in row)
        for row in records
    ]
    frame = pd.DataFrame.from_records(normalized_records, columns=columns)
    metadata = {
        "type": "postgresql",
        "table": f"{schema}.{table_name}",
        "sample_limit": sample_rows,
        "rows_loaded": int(len(frame)),
        "columns_loaded": int(len(frame.columns)),
        "read_only_transaction": True,
        "sampling_note": (
            "Reads up to the first N rows returned by PostgreSQL; without ORDER BY, "
            "the selected rows are not guaranteed to be deterministic."
        ),
    }
    return frame, metadata
