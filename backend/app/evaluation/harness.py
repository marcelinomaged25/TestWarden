"""Evaluation harness over repositories (Sections 5.3, Chapter 10).

Runs TestWarden over the evaluation set and produces the metrics report:
coverage delta, mutation score, attempts per accepted test, cost per
accepted test, and the baseline and ablation comparisons of Section 10.4.
Python repositories only this term.
"""

from dataclasses import dataclass


@dataclass
class MetricsReport:
    """Aggregate metrics for one evaluation run (Section 10.3)."""

    repositories: int = 0
    coverage_delta: float = 0.0
    mutation_score: float = 0.0
    attempts_per_accepted: float = 0.0
    cost_per_accepted_usd: float = 0.0


def evaluate(repository_list: list[str]) -> MetricsReport:
    """Run the harness over the given repositories. Owned by stream 8."""
    raise NotImplementedError("evaluate: implement per Chapter 10 (stream 8)")
