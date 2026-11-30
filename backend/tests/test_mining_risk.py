"""Risk formulas of Section 6.2."""

from datetime import datetime, timedelta, timezone

from app.mining.git_history import is_fix_commit
from app.mining.risk import normalise, risk_score


def test_no_fixes_scores_zero():
    assert risk_score(0, None) == 0.0
    assert risk_score(3, None) == 0.0


def test_recent_fix_scores_count():
    now = datetime.now(timezone.utc)
    assert risk_score(2, now, now) == 2.0
    half_life_ago = now - timedelta(days=180)
    assert risk_score(2, half_life_ago, now) == 1.0


def test_fix_commit_filter():
    assert is_fix_commit("Fix null pointer in checkout")
    assert is_fix_commit("BUG: wrong total")
    assert not is_fix_commit("Add feature flag")


def test_normalise():
    assert normalise([0.0, 2.0, 4.0]) == [0.0, 0.5, 1.0]
    assert normalise([]) == []
