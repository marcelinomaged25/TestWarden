"""Project endpoints (Section 6.9)."""

from fastapi import APIRouter

from app.routers.schemas import ProjectCreate, RunCreate

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("")
def create_project(body: ProjectCreate) -> dict:
    """Create a project from repository URL, branch and language; start ingestion.

    The language field selects the adapter; an unknown language fails with a
    clear message (Section 8.3.2). Response shape in Appendix E. Owned by
    stream 7.
    """
    raise NotImplementedError("create_project: implement per Section 6.9 (stream 7)")


@router.get("")
def list_projects() -> list:
    """List the user's projects (Section 6.9). Owned by stream 7."""
    raise NotImplementedError("list_projects: implement per Section 6.9 (stream 7)")


@router.get("/{project_id}")
def get_project(project_id: str) -> dict:
    """Project details and the compatibility check result (Section 6.1)."""
    raise NotImplementedError("get_project: implement per Section 6.9 (stream 7)")


@router.get("/{project_id}/functions")
def list_functions(project_id: str) -> list:
    """Function table with coverage status and risk, ordered by priority (6.3)."""
    raise NotImplementedError("list_functions: implement per Section 6.9 (stream 7)")


@router.post("/{project_id}/runs")
def start_run(project_id: str, body: RunCreate) -> dict:
    """Start a run; the body may restrict the set of functions (Section 6.9)."""
    raise NotImplementedError("start_run: implement per Section 6.9 (stream 7)")


@router.get("/{project_id}/flaky")
def flaky_report(project_id: str) -> dict:
    """Flaky-test report (feature 3, owned by stream 5)."""
    raise NotImplementedError("flaky_report: implement per Section 6.9 (stream 5)")
