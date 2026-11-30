"""Language registry endpoint (Section 8.3.2)."""

from fastapi import APIRouter

from app.languages import registry

router = APIRouter(prefix="/languages", tags=["languages"])


@router.get("")
def list_languages() -> list[dict]:
    """List the registered adapters with their tool versions (Section 8.3.2)."""
    return [
        {
            "id": a.id,
            "file_extensions": list(a.file_extensions),
            "sandbox_image": a.sandbox_image,
        }
        for a in registry.list_adapters()
    ]
