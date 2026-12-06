"""Repository compatibility check (Section 6.1).

Shown in the dashboard before a run: build file found, image available or
buildable, number of functions parsed, git history length. A project that
fails this check cannot start a run, and the reason is shown.
"""

from dataclasses import dataclass


@dataclass
class CompatibilityReport:
    """The pre-run check result (Section 6.1 + 3-tier EnvironmentResolver preflight)."""

    compatible: bool
    resolution_tier: str | None = None
    build_file: str | None = None
    image_available: bool = False
    preflight_passed: bool = False
    functions_parsed: int | None = None
    git_commits: int | None = None
    reason: str | None = None


def check_compatibility(project_id: str) -> CompatibilityReport:
    """Run the compatibility check for a project. Owned by stream 2."""
    raise NotImplementedError("check_compatibility: implement per Section 6.1 (stream 2)")
