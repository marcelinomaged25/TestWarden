"""Run endpoints (Section 6.9)."""

from fastapi import APIRouter

router = APIRouter(prefix="/runs", tags=["runs"])


@router.get("/{run_id}")
def get_run(run_id: str) -> dict:
    """Run status, per-function progress and metrics (Appendix E). Owned by stream 7."""
    raise NotImplementedError("get_run: implement per Section 6.9 (stream 7)")


@router.get("/{run_id}/tests")
def list_tests(run_id: str) -> list:
    """Generated tests with status, attempts and explanations (Section 6.9)."""
    raise NotImplementedError("list_tests: implement per Section 6.9 (stream 7)")


@router.get("/{run_id}/report")
def run_report(run_id: str) -> dict:
    """Coverage before and after, mutation score, attempts and cost (Section 6.9)."""
    raise NotImplementedError("run_report: implement per Section 6.9 (stream 7)")


@router.get("/{run_id}/export")
def export_run(run_id: str) -> dict:
    """PR-ready files as an archive (Section 6.9). Owned by stream 7."""
    raise NotImplementedError("export_run: implement per Section 6.9 (stream 7)")
