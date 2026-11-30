"""Minimal, idempotent CSV-to-SQLite data pipeline (stdlib + pandas)."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
import pandas as pd


def run_pipeline(source: Path, database: Path, table: str = "observations") -> int:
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
    with sqlite3.connect(database) as connection:
        frame.to_sql(f"_{table}_stage", connection, if_exists="replace", index=False)
        columns = list(frame.columns)
        quoted = ", ".join('"' + c.replace('"', '""') + '"' for c in columns)
        updates = ", ".join(
            f'"{c.replace(chr(34), chr(34)*2)}"=excluded."{c.replace(chr(34), chr(34)*2)}"'
            for c in columns if c != "record_id"
        )
        connection.execute(
            f'CREATE TABLE IF NOT EXISTS "{table}" '
            f'(record_id TEXT PRIMARY KEY, {", ".join("\"" + c.replace(chr(34), chr(34)*2) + "\"" + " TEXT" for c in columns if c != "record_id")})'
        )
        connection.execute(
            f'INSERT INTO "{table}" ({quoted}) SELECT {quoted} FROM "_{table}_stage" '
            f'WHERE 1 ON CONFLICT(record_id) DO UPDATE SET {updates}'
        )
        connection.execute(f'DROP TABLE "_{table}_stage"')
        count = connection.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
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
