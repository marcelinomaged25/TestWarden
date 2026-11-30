"""Coverage measurement in the sandbox (Section 6.4.3).

Runs the adapter's coverage_command with branch measurement, converts the
report through adapter.parse_coverage, then applies the join of
app.coverage.join. Execution says nothing about test strength; that is what
the mutation score measures (Section 6.4.1, rule 6).
"""

from app.coverage.join import join_coverage  # noqa: F401  (re-exported boundary)
from app.languages.base import LanguageAdapter
from app.sandbox.manager import SandboxManager


def measure_project_coverage(project_id: str, adapter: LanguageAdapter, sandbox: SandboxManager) -> float:
    """Measure whole-project coverage and update every function's status.

    Returns the share of executable body lines executed across all measured
    functions (Section 6.4.3). Owned by stream 4.
    """
    raise NotImplementedError("measure_project_coverage: implement per Section 6.4.3 (stream 4)")
