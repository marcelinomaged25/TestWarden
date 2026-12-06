"""Level registry endpoint (mirrors GET /languages)."""

from fastapi import APIRouter

from app.levels import level_registry

router = APIRouter(prefix="/levels", tags=["levels"])


@router.get("")
def list_levels() -> list[dict]:
    """List registered level adapters, active test types, and quality gates."""
    return [
        {
            "id": a.id,
            "display_name": a.manifest.display_name,
            "supported_test_types": list(a.manifest.supported_test_types),
            "active_test_types": list(a.manifest.active_test_types),
            "environment": a.manifest.environment,
            "supports_mutation_gate": a.manifest.supports_mutation_gate,
        }
        for a in level_registry.list_adapters()
    ]
