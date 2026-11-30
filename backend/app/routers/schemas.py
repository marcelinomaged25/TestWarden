"""Request and response schemas for the REST API (Section 6.9, Appendix E)."""

from pydantic import BaseModel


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
    """POST /projects body (Appendix E). Creation starts ingestion."""

    name: str
    repo_url: str
    default_branch: str = "main"
    language: str  # selects the adapter; unknown languages fail with a clear message (8.3.2)


class RunCreate(BaseModel):
    """POST /projects/{id}/runs body. May restrict the set of functions."""

    function_ids: list[str] | None = None
