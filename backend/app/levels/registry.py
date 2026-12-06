"""Level registry and plug-in discovery (parallel to LanguageAdapter registry)."""

from __future__ import annotations

from importlib.metadata import entry_points

from app.levels.base import LEVEL_TEST_TYPE_SUPPORT, VALID_TEST_TYPES, LevelAdapter
from app.levels.unit import UnitLevelAdapter

ENTRY_POINT_GROUP = "testwarden.levels"


class LevelRegistry:
    """Maps a level id ('unit', 'integration', 'e2e') to its LevelAdapter."""

    def __init__(self) -> None:
        self._adapters: dict[str, LevelAdapter] = {"unit": UnitLevelAdapter()}

    def load_entry_points(self) -> None:
        """Load additional level adapters declared under testwarden.levels."""
        for ep in entry_points(group=ENTRY_POINT_GROUP):
            self._adapters[ep.name] = ep.load()()

    def get(self, level_id: str) -> LevelAdapter:
        """Return the adapter for a run's level field; raises KeyError if unknown."""
        return self._adapters[level_id]

    def list_adapters(self) -> list[LevelAdapter]:
        """Return all registered level adapters (for GET /levels)."""
        return list(self._adapters.values())

    def validate_combination(self, level_id: str, test_types: list[str] | tuple[str, ...]) -> None:
        """Validate that a level and test_types selection is both legal and supported.

        Enforces the corrected Level x Test Type matrix (e.g. rejects 'mutation'
        as a test type, rejects 'contract' at unit level, and rejects
        'property_based' at e2e level).
        """
        if level_id not in LEVEL_TEST_TYPE_SUPPORT:
            raise ValueError(f"Unknown level '{level_id}'. Valid levels: {sorted(LEVEL_TEST_TYPE_SUPPORT)}")
        if not test_types:
            raise ValueError("At least one test type must be selected.")

        supported = LEVEL_TEST_TYPE_SUPPORT[level_id]
        for test_type in test_types:
            if test_type == "mutation":
                raise ValueError(
                    "'mutation' is a post-acceptance Quality Gate (Phase 2, unit-only), not a test type."
                )
            if test_type not in VALID_TEST_TYPES:
                raise ValueError(f"Unknown test type '{test_type}'. Valid types: {VALID_TEST_TYPES}")
            if test_type not in supported:
                raise ValueError(
                    f"Test type '{test_type}' is not supported for level '{level_id}'. "
                    f"Supported types: {supported}"
                )

        if level_id not in self._adapters:
            raise KeyError(
                f"Level '{level_id}' is not implemented in this phase. "
                f"Active levels: {sorted(self._adapters)}"
            )


level_registry = LevelRegistry()
