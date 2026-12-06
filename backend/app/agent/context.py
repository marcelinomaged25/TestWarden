"""Shared context passed through the agent loop (Section 7.4.2)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from app.languages.base import FunctionDef
from app.sandbox.results import RunResult


@dataclass
class RunContext:
    """Everything one run needs: repo path, level/types, sandbox, models, budget.

    All repair retries (including static/import failures) are charged against
    `settings.max_attempts` so no target can enter an infinite retry loop.
    """

    run_id: str
    repo: Path
    level: str = "unit"
    test_types: tuple[str, ...] = ("behavior",)

    def gap(self, fn: FunctionDef) -> str:
        """Which body lines and branches are not executed (Section 6.5, plan)."""
        raise NotImplementedError("RunContext.gap: implement per Section 6.5 (stream 6)")

    def accept(
        self,
        fn: FunctionDef,
        source: str,
        attempt: int,
        result: RunResult,
        coverage_delta: float = 0.0,
    ) -> TestRecord:
        """Store an accepted test flagged `needs_human_review = True` (stream 7)."""
        raise NotImplementedError("RunContext.accept: implement per Section 6.5 (stream 7)")


@dataclass
class TestRecord:
    """What the loop returns for one target (Section 7.4.2)."""

    function: str
    status: str  # accepted, failed, flaky, skipped
    attempts: int
    test_code: str | None = None
    level: str = "unit"
    test_type: str = "behavior"
    coverage_delta: float = 0.0
    needs_human_review: bool = True
    review_status: str = "pending"
