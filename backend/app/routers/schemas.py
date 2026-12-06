"""Request and response schemas for the REST API (Section 6.9, Appendix E)."""

from typing import Any, Literal

from pydantic import BaseModel, Field


class RegisterRequest(BaseModel):
    email: str
    password: str
    full_name: str = ""


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProjectCreate(BaseModel):
    """POST /projects body (Appendix E). Supports optional Tier 1 env override."""

    name: str
    repo_url: str
    default_branch: str = "main"
    language: str = "python"  # selects default adapter; unknown languages fail loudly (8.3.2)
    env_override: dict[str, Any] | None = None


class RunCreate(BaseModel):
    """POST /projects/{id}/runs body. Selects level, test types, and optional target subset."""

    level: str = "unit"
    test_types: list[str] = Field(default_factory=lambda: ["behavior"])
    function_ids: list[str] | None = None


class TestReviewRequest(BaseModel):
    """POST /runs/{run_id}/tests/{test_id}/review body (Human Review Gate)."""

    review_status: Literal["approved", "rejected"]
