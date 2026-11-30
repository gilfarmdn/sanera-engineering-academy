"""Minimal, idempotent CSV-to-SQLite data pipeline."""
from __future__ import annotations

import argparse
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def quote_identifier(value: str) -> str:
    """Safely quote a SQLite identifier."""
    return '"' + value.replace('"', '""') + '"'


def run_pipeline(source: Path, database: Path, table: str = "observations") -> int:
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", table):
        raise ValueError("table must be a simple SQL identifier")
    if not source.is_file():
        raise FileNotFoundError(source)

    frame = pd.read_csv(source)
    if "record_id" not in frame.columns:
        raise ValueError("Input must contain a unique record_id column")
    if frame["record_id"].isna().any():
        raise ValueError("record_id cannot be null")
    if frame["record_id"].duplicated().any():
        raise ValueError("record_id must be unique within each input batch")

    frame["ingested_at_utc"] = datetime.now(timezone.utc).isoformat()
    database.parent.mkdir(parents=True, exist_ok=True)
    target = quote_identifier(table)
    stage_name = quote_identifier(f"_{table}_stage")
    columns = list(frame.columns)
    quoted_columns = ", ".join(quote_identifier(column) for column in columns)
    definitions = ", ".join(
        f"{quote_identifier(column)} TEXT"
        for column in columns
        if column != "record_id"
    )
    updates = ", ".join(
        f"{quote_identifier(column)}=excluded.{quote_identifier(column)}"
        for column in columns
        if column not in {"record_id", "ingested_at_utc"}
    )

    with sqlite3.connect(database) as connection:
        frame.to_sql(f"_{table}_stage", connection, if_exists="replace", index=False)
        connection.execute(
            f"CREATE TABLE IF NOT EXISTS {target} "
            f"(record_id TEXT PRIMARY KEY, {definitions})"
        )
        connection.execute(
            f"INSERT INTO {target} ({quoted_columns}) "
            f"SELECT {quoted_columns} FROM {stage_name} "
            f"WHERE 1 ON CONFLICT(record_id) DO UPDATE SET {updates}"
        )
        connection.execute(f"DROP TABLE {stage_name}")
        count = connection.execute(f"SELECT COUNT(*) FROM {target}").fetchone()[0]
    return int(count)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--database", type=Path, default=Path("warehouse.sqlite"))
    parser.add_argument("--table", default="observations")
    args = parser.parse_args()
    total = run_pipeline(args.source, args.database, args.table)
    print(f"Pipeline complete. Rows in target table: {total}")


if __name__ == "__main__":
    main()
