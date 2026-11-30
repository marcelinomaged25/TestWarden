"""Risk scoring (Section 6.2).

risk_score = fix_commit_count * recency_weight(last_fix_at)
recency_weight(d) = 0.5 ** (days_since(d) / half_life_days)

A function with no fixes has score zero. The half-life is a configuration
value (Settings.risk_half_life_days). The score is used for ordering only.
"""

from datetime import datetime, timezone

from app.config import settings


def recency_weight(last_fix_at: datetime, now: datetime | None = None) -> float:
    """Exponential recency decay with the configured half-life (Section 6.2)."""
    now = now or datetime.now(timezone.utc)
    days = (now - last_fix_at).total_seconds() / 86400
    return 0.5 ** (days / settings.risk_half_life_days)


def risk_score(fix_commit_count: int, last_fix_at: datetime | None, now: datetime | None = None) -> float:
    """Combine fix count with recency (Section 6.2). Zero when there are no fixes."""
    if fix_commit_count <= 0 or last_fix_at is None:
        return 0.0
    return fix_commit_count * recency_weight(last_fix_at, now)


def normalise(scores: list[float]) -> list[float]:
    """Normalise risk to 0..1 within a project for the priority queue (Section 6.3)."""
    top = max(scores, default=0.0)
    if top <= 0:
        return [0.0 for _ in scores]
    return [s / top for s in scores]
