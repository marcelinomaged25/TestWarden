"""Shared context passed through the agent loop (Section 7.4.2)."""

from dataclasses import dataclass
from pathlib import Path

from app.languages.base import FunctionDef
from app.sandbox.results import RunResult


@dataclass
class RunContext:
    """Everything one run needs: repo path, sandbox, models, budget.

    gap(fn) returns the coverage gap for the plan prompt (Section 6.5, plan
    step); accept(...) stores an accepted test and records attempts;
    import_retries tracks the import-fix loop that does not spend attempts.
    """

    run_id: str
    repo: Path
    import_retries: int = 0

    def gap(self, fn: FunctionDef) -> str:
        """Which body lines and branches are not executed (Section 6.5, plan)."""
        raise NotImplementedError("RunContext.gap: implement per Section 6.5 (stream 6)")

    def accept(self, fn: FunctionDef, source: str, attempt: int, result: RunResult) -> "TestRecord":
        """Store an accepted test and record attempts (Section 6.5, flowchart)."""
        raise NotImplementedError("RunContext.accept: implement per Section 6.5 (stream 7)")


@dataclass
class TestRecord:
    """What the loop returns for one function (Section 7.4.2)."""

    function: str
    status: str  # accepted, failed, flaky, skipped
    attempts: int
    test_code: str | None = None
