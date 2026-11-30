"""Auth endpoints (Section 6.9). Passwords are stored as salted hashes."""

from fastapi import APIRouter

from app.routers.schemas import LoginRequest, RegisterRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
def register(body: RegisterRequest) -> dict:
    """Create a user (Section 6.9). Hash the password, reject duplicates.

    Owned by stream 7.
    """
    raise NotImplementedError("register: implement per Section 6.9 (stream 7)")


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest) -> TokenResponse:
    """Verify credentials and return a bearer access token (Section 6.9).

    Owned by stream 7.
    """
    raise NotImplementedError("login: implement per Section 6.9 (stream 7)")
