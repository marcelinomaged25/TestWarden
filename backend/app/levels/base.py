"""The LevelAdapter interface, PromptComposer, and FixtureHook contracts.

Keeps the core level-neutral without duplicating LanguageAdapter methods:
- LevelAdapter owns what a target is, which execution environment is needed,
  case planning, level-scoped prompt rules, and acceptance criteria.
- LanguageAdapter owns AST parsing, static/semantic verification, CLI commands,
  report parsing, and language-idiomatic prompt templates.
- PromptComposer merges level rules with language prompt packs.
- FixtureHook bridges level + language data seeding inside provision_env.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, Protocol, runtime_checkable

if TYPE_CHECKING:
    from app.env.schema import ResolvedEnv
    from app.languages.base import FunctionDef, PromptPack
    from app.sandbox.results import RunResult

VALID_LEVELS: tuple[str, ...] = ("unit", "integration", "e2e")
# Mutation testing is a Quality Gate (Phase 2, unit-only), NOT a test type.
VALID_TEST_TYPES: tuple[str, ...] = ("behavior", "regression", "property_based", "contract")

# Corrected Level x Test Type compatibility matrix.
LEVEL_TEST_TYPE_SUPPORT: dict[str, tuple[str, ...]] = {
    "unit": ("behavior", "regression", "property_based"),
    "integration": ("behavior", "regression", "property_based", "contract"),
    "e2e": ("behavior", "regression", "contract"),
}


@dataclass(frozen=True)
class LevelManifest:
    """Metadata declared by every LevelAdapter and exposed via GET /levels."""

    id: str
    display_name: str
    supported_test_types: tuple[str, ...]
    active_test_types: tuple[str, ...]
    environment: str  # docker_sandbox | docker_compose | preview
    supports_mutation_gate: bool = False


@dataclass
class TestCasePlan:
    """Planned test scenarios for one target at a given level."""

    target: FunctionDef
    level: str
    test_types: tuple[str, ...]
    scenarios: list[str] = field(default_factory=list)


@dataclass
class AcceptanceResult:
    """Outcome of evaluate_acceptance, run BEFORE the 3x flaky check.

    Prevents wasting three clean container reruns on tests that fail, add
    zero coverage on the target, or rely on trivial/tautological assertions.
    """

    accepted: bool
    passed: bool
    coverage_delta: float
    assertions_valid: bool
    reasons: list[str] = field(default_factory=list)


@dataclass
class ComposedPrompt:
    """Merged level rules + language prompt pack built by PromptComposer."""

    level_id: str
    test_types: tuple[str, ...]
    level_rules: str
    language_pack: PromptPack

    def render_system_rules(self) -> str:
        """Combine level scope rules with language style notes."""
        parts = [self.level_rules.strip()]
        if self.language_pack.style_notes.strip():
            parts.append(self.language_pack.style_notes.strip())
        return "\n\n".join(p for p in parts if p)


class PromptComposer:
    """Combines LevelAdapter.level_prompt_rules with LanguageAdapter.prompt_pack."""

    @staticmethod
    def compose(
        level: LevelAdapter,
        language_pack: PromptPack,
        test_types: tuple[str, ...] = ("behavior",),
    ) -> ComposedPrompt:
        """Build a unified ComposedPrompt without colliding adapter interfaces."""
        return ComposedPrompt(
            level_id=level.id,
            test_types=test_types,
            level_rules=level.level_prompt_rules(test_types),
            language_pack=language_pack,
        )


@runtime_checkable
class FixtureHook(Protocol):
    """Bridges Level + Language data seeding during provision_env.

    The level declares what state must exist; the language/framework hook
    executes seeding and cleanup inside the provisioned runtime environment
    (never during static_check).
    """

    def seed(self, env_handle: Any) -> None: ...
    def cleanup(self, env_handle: Any) -> None: ...


@runtime_checkable
class LevelAdapter(Protocol):
    """Disjoint interface for one test level (unit, integration, e2e)."""

    id: str
    manifest: LevelManifest

    def select_targets(self, functions: list[FunctionDef], repo: Path) -> list[FunctionDef]: ...
    def provision_env(
        self,
        resolved_env: ResolvedEnv,
        image_tag: str,
        fixture_hook: FixtureHook | None = None,
    ) -> Any: ...
    def plan_cases(
        self,
        target: FunctionDef,
        test_types: tuple[str, ...],
        coverage_gap_summary: str,
    ) -> TestCasePlan: ...
    def level_prompt_rules(self, test_types: tuple[str, ...]) -> str: ...
    def evaluate_acceptance(
        self,
        run_result: RunResult,
        coverage_delta: float,
        test_source: str,
    ) -> AcceptanceResult: ...
