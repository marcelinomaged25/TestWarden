"""The coverage join: tool output to the four-state function status.

Rules (Section 6.4.1): coverage tools measure executed lines, not whether a
function has its own test. TestWarden maps coverage to executable body lines
only (definition line, decorators and signature excluded) and applies:

  uncovered  - no body line was executed
  partial    - some body lines executed, or some branches missing
  covered    - every executable body line executed and no branch missing
  unknown    - the file was not measured (never reported as 0%)
  not_counted- no executable body line (one-line function); excluded from
               the function percentage (Section 6.4.2)
"""

import enum

from app.db.models import Function
from app.languages.base import FileCoverage


class CoverageStatus(str, enum.Enum):
    """The is_covered states of Appendix F."""

    UNCOVERED = "uncovered"
    PARTIAL = "partial"
    COVERED = "covered"
    UNKNOWN = "unknown"
    NOT_COUNTED = "not_counted"


def coverage_gap(status: CoverageStatus) -> float:
    """Ranking weight of a status (Section 6.3)."""
    return {
        CoverageStatus.UNCOVERED: 1.0,
        CoverageStatus.PARTIAL: 0.5,
        CoverageStatus.COVERED: 0.0,
        CoverageStatus.UNKNOWN: 0.25,
        CoverageStatus.NOT_COUNTED: 0.0,
    }[status]


def classify_function(function: Function, file_coverage: FileCoverage | None) -> CoverageStatus:
    """Apply the Section 6.4.1 rule to one function and its file's coverage.

    file_coverage is None when the file was not measured (unknown). Owned by
    stream 4.
    """
    raise NotImplementedError("classify_function: implement the rules of Section 6.4.1 (stream 4)")


def join_coverage(functions: list[Function], coverages: list[FileCoverage]) -> dict:
    """Intersect per-file line sets with function body ranges and store status.

    Writes functions.is_covered and returns the run-level share of executed
    executable body lines used for coverage_before / coverage_after
    (Section 6.4.3). Owned by stream 4.
    """
    raise NotImplementedError("join_coverage: implement per Section 6.4.3 (stream 4)")
