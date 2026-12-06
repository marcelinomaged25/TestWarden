"""Level adapter registry, protocol compliance, and matrix validation tests."""

import pytest

from app.levels import LevelAdapter, level_registry
from app.levels.unit import UnitLevelAdapter


def test_unit_level_registered():
    adapter = level_registry.get("unit")
    assert isinstance(adapter, UnitLevelAdapter)
    assert adapter.id == "unit"
    assert isinstance(adapter, LevelAdapter)


def test_unknown_level_raises():
    with pytest.raises(KeyError):
        level_registry.get("integration")


def test_matrix_rejects_mutation_as_test_type():
    with pytest.raises(ValueError, match="Quality Gate"):
        level_registry.validate_combination("unit", ["mutation"])


def test_matrix_rejects_invalid_combinations():
    with pytest.raises(ValueError):
        level_registry.validate_combination("unit", ["contract"])
    with pytest.raises(ValueError):
        level_registry.validate_combination("e2e", ["property_based"])


def test_unit_methods_are_skeletons():
    adapter = level_registry.get("unit")
    with pytest.raises(NotImplementedError):
        adapter.level_prompt_rules(("behavior",))
