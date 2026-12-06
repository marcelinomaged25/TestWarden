"""The database tables and key Phase 1 architecture columns exist."""

from app.db import models  # noqa: F401  (registers all tables)
from app.db.base import Base


def test_tables_exist():
    assert set(Base.metadata.tables) == {
        "users",
        "projects",
        "env_configs",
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


def test_env_config_is_one_to_one():
    table = Base.metadata.tables["env_configs"]
    assert table.c.project_id.unique
    assert {"resolution_tier", "config_yaml", "override_json"} <= set(table.columns.keys())


def test_run_and_test_phase1_columns():
    run_cols = set(Base.metadata.tables["runs"].columns.keys())
    assert {"level", "test_types", "env_resolution_tier", "env_error"} <= run_cols

    test_cols = set(Base.metadata.tables["generated_tests"].columns.keys())
    assert {"level", "test_type", "coverage_delta", "needs_human_review", "review_status"} <= test_cols
