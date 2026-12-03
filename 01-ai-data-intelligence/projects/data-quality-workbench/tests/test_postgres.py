import sys
from decimal import Decimal
import types

import pandas as pd
import pytest

from data_quality_workbench.postgres import (
    load_postgresql_table,
    parse_table_identifier,
)


def test_parse_table_identifier_requires_schema():
    assert parse_table_identifier("public.sales") == ("public", "sales")
    with pytest.raises(ValueError):
        parse_table_identifier("sales")
    with pytest.raises(ValueError):
        parse_table_identifier("public.sales.archive")


def test_connection_environment_variable_is_required(monkeypatch):
    monkeypatch.delenv("DQW_POSTGRESQL_URL", raising=False)
    with pytest.raises(RuntimeError, match="DQW_POSTGRESQL_URL"):
        load_postgresql_table(table="public.sales")


def test_sample_limit_must_be_positive(monkeypatch):
    with pytest.raises(ValueError, match="sample_rows"):
        load_postgresql_table(table="public.sales", sample_rows=0)


def test_load_postgresql_table_uses_read_only_and_safe_identifiers(monkeypatch):
    calls = []

    class FakeIdentifier:
        def __init__(self, value):
            self.value = value

    class FakeStatement:
        def __init__(self, template):
            self.template = template

        def format(self, *parts):
            calls.append(("format", parts))
            return self

    class FakeSQL:
        @staticmethod
        def SQL(value):
            return FakeStatement(value)

        @staticmethod
        def Identifier(value):
            return FakeIdentifier(value)

    class FakeCursor:
        description = [types.SimpleNamespace(name="id"), types.SimpleNamespace(name="amount")]

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def execute(self, statement, params=None):
            calls.append((str(statement), params))

        def fetchall(self):
            return [(1, Decimal('12.50')), (2, Decimal('18.00'))]

    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def cursor(self):
            return FakeCursor()

    fake_psycopg = types.ModuleType("psycopg")
    fake_psycopg.Error = Exception
    fake_psycopg.connect = lambda conninfo: FakeConnection()
    fake_psycopg.sql = FakeSQL
    fake_psycopg.__dict__["sql"] = FakeSQL

    monkeypatch.setitem(sys.modules, "psycopg", fake_psycopg)
    monkeypatch.setenv("DQW_POSTGRESQL_URL", "postgresql://example:secret@localhost/db")

    frame, metadata = load_postgresql_table(
        table="public.sales", sample_rows=25
    )

    assert isinstance(frame, pd.DataFrame)
    assert frame.to_dict("records") == [
        {"id": 1, "amount": 12.5},
        {"id": 2, "amount": 18.0},
    ]
    assert metadata["read_only_transaction"] is True
    assert metadata["rows_loaded"] == 2
    assert calls[1] == ("SET TRANSACTION READ ONLY", None)
    assert calls[2][1] == (25,)
    assert [part.value for part in calls[0][1]] == ["public", "sales"]
