"""UnitLevelAdapter: Phase 1 built-in level adapter skeleton (isolated functions)."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Any

from app.levels.base import (
    AcceptanceResult,
    FixtureHook,
    LevelManifest,
    TestCasePlan,
)

if TYPE_CHECKING:
    from app.env.schema import ResolvedEnv
    from app.languages.base import FunctionDef
    from app.sandbox.results import RunResult

MANIFEST = LevelManifest(
    id="unit",
    display_name="Unit",
    supported_test_types=("behavior", "regression", "property_based"),
    active_test_types=("behavior",),
    environment="docker_sandbox",
    supports_mutation_gate=True,
)


class UnitLevelAdapter:
    """Level adapter skeleton for isolated unit tests (Phase 1 active slice)."""

    id = "unit"
    manifest = MANIFEST

    def select_targets(self, functions: list[FunctionDef], repo: Path) -> list[FunctionDef]:
        """Select unit-testable functions/methods from parsed AST definitions.

        Owned by stream 2.
        """
        raise NotImplementedError("UnitLevelAdapter.select_targets: implement for Phase 1 (stream 2)")

    def provision_env(
        self,
        resolved_env: ResolvedEnv,
        image_tag: str,
        fixture_hook: FixtureHook | None = None,
    ) -> Any:
        """Provision a locked-down Docker sandbox (network OFF, read-only repo + writable overlay).

        Owned by stream 5.
        """
        raise NotImplementedError("UnitLevelAdapter.provision_env: implement for Phase 1 (stream 5)")

    def plan_cases(
        self,
        target: FunctionDef,
        test_types: tuple[str, ...],
        coverage_gap_summary: str,
    ) -> TestCasePlan:
        """Plan unit test cases (normal paths, boundaries, exceptions) for one function.

        Owned by stream 6.
        """
        raise NotImplementedError("UnitLevelAdapter.plan_cases: implement for Phase 1 (stream 6)")

    def level_prompt_rules(self, test_types: tuple[str, ...]) -> str:
        """Return level-scoped prompt rules for isolated unit tests.

        Owned by stream 6.
        """
        raise NotImplementedError("UnitLevelAdapter.level_prompt_rules: implement for Phase 1 (stream 6)")

    def evaluate_acceptance(
        self,
        run_result: RunResult,
        coverage_delta: float,
        test_source: str,
    ) -> AcceptanceResult:
        """Verify pass + coverage_delta > 0 + non-trivial assertions BEFORE flaky reruns.

        Owned by streams 4 and 6.
        """
        raise NotImplementedError("UnitLevelAdapter.evaluate_acceptance: implement for Phase 1 (streams 4, 6)")
