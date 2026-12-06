"""Run endpoints (Section 6.9 + SSE progress & Human Review Gate)."""

from fastapi import APIRouter

from app.routers.schemas import TestReviewRequest

router = APIRouter(prefix="/runs", tags=["runs"])


@router.get("/{run_id}")
def get_run(run_id: str) -> dict:
    """Run status (including env_setup_required), per-target progress and metrics. Owned by stream 7."""
    raise NotImplementedError("get_run: implement per Section 6.9 (stream 7)")


@router.get("/{run_id}/events")
def stream_run_events(run_id: str) -> dict:
    """Server-Sent Events (SSE) progress stream backed by Redis pub/sub. Owned by stream 7."""
    raise NotImplementedError("stream_run_events: implement SSE via Redis pub/sub (stream 7)")


@router.get("/{run_id}/tests")
def list_tests(run_id: str) -> list:
    """Generated tests with status, coverage_delta, attempts, review_status and explanations."""
    raise NotImplementedError("list_tests: implement per Section 6.9 (stream 7)")


@router.post("/{run_id}/tests/{test_id}/review")
def review_test(run_id: str, test_id: str, body: TestReviewRequest) -> dict:
    """Human Review Gate (Oracle-problem safeguard): approve or reject before Draft PR export.

    Owned by stream 7.
    """
    raise NotImplementedError("review_test: update review_status for generated test (stream 7)")


@router.get("/{run_id}/report")
def run_report(run_id: str) -> dict:
    """Coverage before and after, Phase 2 mutation score, attempts, cost and Oracle warning."""
    raise NotImplementedError("run_report: implement per Section 6.9 (stream 7)")


@router.get("/{run_id}/export")
def export_run(run_id: str) -> dict:
    """Export human-approved tests as PR-ready files or Draft PR (Section 6.9). Owned by stream 7."""
    raise NotImplementedError("export_run: implement Draft PR / archive export (stream 7)")
