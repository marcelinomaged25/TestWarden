"""The seven tables of Section 6.8 exist with their key columns."""

from app.db import models  # noqa: F401  (registers all tables)
from app.db.base import Base


def test_seven_tables_exist():
    assert set(Base.metadata.tables) == {
        "users",
        "projects",
        "functions",
        "risk_profiles",
        "runs",
        "generated_tests",
        "results",
    }


def test_function_table_columns():
    cols = set(Base.metadata.tables["functions"].columns.keys())
    assert {
        "id",
        "project_id",
        "file_path",
        "name",
        "start_line",
        "end_line",
        "body_start_line",
        "complexity",
        "is_covered",
    } <= cols


def test_risk_profile_is_one_to_one():
    table = Base.metadata.tables["risk_profiles"]
    assert table.c.function_id.unique
