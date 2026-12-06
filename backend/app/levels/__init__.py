"""Level adapters package: keeps the core level-neutral."""

from app.levels.base import (
    LEVEL_TEST_TYPE_SUPPORT,
    VALID_LEVELS,
    VALID_TEST_TYPES,
    AcceptanceResult,
    ComposedPrompt,
    FixtureHook,
    LevelAdapter,
    LevelManifest,
    PromptComposer,
    TestCasePlan,
)
from app.levels.registry import LevelRegistry, level_registry

__all__ = [
    "AcceptanceResult",
    "ComposedPrompt",
    "FixtureHook",
    "LEVEL_TEST_TYPE_SUPPORT",
    "LevelAdapter",
    "LevelManifest",
    "LevelRegistry",
    "PromptComposer",
    "TestCasePlan",
    "VALID_LEVELS",
    "VALID_TEST_TYPES",
    "level_registry",
]
