"""Three-tier hybrid EnvironmentResolver skeleton (replaces pure auto-detect).

Resolution order:
1. Tier 1 (`EXPLICIT_CONFIG`): UI override merged on top of repo `testwarden.yaml`.
2. Tier 2 (`REPO_INFRA`): Existing repo `Dockerfile` / `docker-compose.yml` / `devcontainer.json`.
3. Tier 3 (`HEURISTIC`): Best-effort fallback from manifests/lockfiles
   (`uv.lock`, `poetry.lock`, `pyproject.toml`, `requirements.txt`).

Every resolved environment must pass `preflight_check(...)` after image build;
failures pause the run with `env_setup_required` before any LLM spend.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from app.env.schema import (
    PreflightResult,
    ResolvedEnv,
    TestWardenConfig,
)

CONFIG_FILENAMES: tuple[str, ...] = ("testwarden.yaml", "testwarden.yml", ".testwarden.yaml")
DOCKERFILE_CANDIDATES: tuple[str, ...] = ("Dockerfile", "docker/Dockerfile")
COMPOSE_CANDIDATES: tuple[str, ...] = ("docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml")


def load_testwarden_yaml(repo: Path) -> tuple[TestWardenConfig, str] | None:
    """Load and validate Tier 1 `testwarden.yaml` from the repository root if present.

    Owned by stream 2.
    """
    raise NotImplementedError("load_testwarden_yaml: parse and validate testwarden.yaml (stream 2)")


class EnvironmentResolver:
    """Skeleton for 3-tier repository environment resolution + preflight gate."""

    def resolve(
        self,
        repo: Path,
        ui_override: dict[str, Any] | None = None,
        language: str = "python",
        level: str = "unit",
    ) -> ResolvedEnv | None:
        """Resolve build & preflight instructions using Tier 1 -> Tier 2 -> Tier 3.

        Returns None when no tier matches (caller sets run status `env_setup_required`).
        Owned by stream 2.
        """
        raise NotImplementedError("EnvironmentResolver.resolve: implement 3-tier resolution (stream 2)")

    def preflight_check(self, resolved: ResolvedEnv, image_tag: str) -> PreflightResult:
        """Run smoke check (e.g. `pytest --collect-only`) inside the cached image.

        On failure, the orchestrator marks the run `env_setup_required` and exits
        before spending any LLM tokens. Owned by streams 2 and 5.
        """
        raise NotImplementedError(
            "EnvironmentResolver.preflight_check: run smoke check in cached sandbox image (streams 2, 5)"
        )
