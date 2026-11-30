"""Normalised execution results (Section 6.6).

Every framework writes JUnit-style XML; the adapter's parse_run converts it
into the common RunResult so the agent loop is identical for every language.
"""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Failure:
    """One test failure: name, message and a stack excerpt (Section 6.6)."""

    name: str
    message: str
    stack: str = ""


@dataclass
class RunResult:
    """The common execution result of one sandbox run (Section 6.6)."""

    passed: bool
    tests_total: int
    failures: list[Failure] = field(default_factory=list)
    log: str = ""  # truncated to a fixed size
    duration_s: float = 0.0
    timed_out: bool = False
    coverage_files: list[str] = field(default_factory=list)  # raw reports in the tmp dir

    def failure_summary(self) -> str:
        """Compact failure text for the repair prompt (Section 7.4.2)."""
        raise NotImplementedError("failure_summary: implement per Section 7.4.2 (stream 6)")


def normalise_junit_xml(raw: Path) -> RunResult:
    """Parse a JUnit-style XML report into a RunResult (Section 6.6).

    Language adapters call this from parse_run with their framework's report.
    Owned by stream 5.
    """
    raise NotImplementedError("normalise_junit_xml: implement per Section 6.6 (stream 5)")
