"""External offline Evaluation Harness (moved OUTSIDE production backend).

Invokes the TestWarden REST API externally against pinned public repositories
(Phase 1: 3 Python repositories; full benchmark: 5-8 public repositories) and
aggregates coverage delta, Phase 2 mutation score, attempts per accepted test,
and cost per accepted test (Chapter 10).
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class PinnedRepository:
    """One pinned benchmark target for reproducible evaluation runs."""

    name: str
    repo_url: str
    commit_sha: str
    language: str = "python"


@dataclass
class MetricsReport:
    """Aggregate metrics for one evaluation run (Section 10.3)."""

    repositories: int = 0
    coverage_delta: float = 0.0
    mutation_score: float = 0.0
    attempts_per_accepted: float = 0.0
    cost_per_accepted_usd: float = 0.0
    per_repo: list[dict] = field(default_factory=list)


def evaluate(
    repository_list: list[PinnedRepository],
    api_url: str = "http://127.0.0.1:8000",
    level: str = "unit",
) -> MetricsReport:
    """Drive TestWarden over pinned repositories via the REST API. Owned by stream 8."""
    raise NotImplementedError("evaluate: drive runs via TestWarden REST API (stream 8)")
