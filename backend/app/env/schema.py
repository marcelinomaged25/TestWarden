"""Pydantic schemas and dataclasses for the 3-tier EnvironmentResolver.

Tier 1 (highest priority): Explicit `testwarden.yaml` or UI override.
Tier 2 (medium priority):  Existing repository Docker / Compose / DevContainer files.
Tier 3 (fallback):         Heuristic lockfile/manifest detection (e.g. pyproject.toml).

All tiers pass through a fail-fast Build -> Preflight gate before any LLM spend.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from pydantic import BaseModel, Field


class ResolutionTier(str, Enum):
    """Which tier resolved a repository's runtime environment."""

    EXPLICIT_CONFIG = "tier_1_explicit"
    REPO_INFRA = "tier_2_repo_infra"
    HEURISTIC = "tier_3_heuristic"


class PythonEnvConfig(BaseModel):
    """Python-specific overrides inside testwarden.yaml."""

    version: str = "3.11"
    install_cmd: str | None = None
    test_cmd: str = "pytest -x -q"
    preflight_cmd: str = "pytest --collect-only -q"
    source_dirs: list[str] = Field(default_factory=lambda: ["src"])
    test_dir: str = "tests"
    env_vars: dict[str, str] = Field(default_factory=dict)


class DockerEnvConfig(BaseModel):
    """Optional Docker / Compose build overrides inside testwarden.yaml."""

    dockerfile: str | None = None
    compose_file: str | None = None
    system_packages: list[str] = Field(default_factory=list)


class RunLimitsConfig(BaseModel):
    """Bounded retry and timeout limits (prevents infinite loops & runaway cost)."""

    max_attempts: int = Field(default=3, ge=1, le=10)
    flaky_reruns: int = Field(default=3, ge=1, le=10)
    run_timeout_sec: int = Field(default=600, ge=30)


class TargetFilterConfig(BaseModel):
    """Glob exclusions for target selection."""

    exclude: list[str] = Field(default_factory=lambda: ["migrations/**", "**/__init__.py"])


class TestWardenConfig(BaseModel):
    """Schema for Tier 1 `testwarden.yaml` or UI override payload."""

    __test__ = False

    language: str = "python"
    level: str = "unit"
    test_types: list[str] = Field(default_factory=lambda: ["behavior"])
    python: PythonEnvConfig = Field(default_factory=PythonEnvConfig)
    docker: DockerEnvConfig = Field(default_factory=DockerEnvConfig)
    limits: RunLimitsConfig = Field(default_factory=RunLimitsConfig)
    targets: TargetFilterConfig = Field(default_factory=TargetFilterConfig)


@dataclass
class ResolvedEnv:
    """Normalised build & preflight plan produced by EnvironmentResolver."""

    tier: ResolutionTier
    language: str
    level: str
    base_image: str
    dockerfile: str | None = None
    compose_file: str | None = None
    install_cmd: list[str] = field(default_factory=list)
    test_cmd: list[str] = field(default_factory=list)
    preflight_cmd: list[str] = field(default_factory=list)
    env_vars: dict[str, str] = field(default_factory=dict)
    system_packages: list[str] = field(default_factory=list)
    source_dirs: list[str] = field(default_factory=list)
    test_dir: str = "tests"
    source_file: str | None = None
    config: TestWardenConfig | None = None


@dataclass
class PreflightResult:
    """Result of the Build -> Preflight smoke check before entering the Agent Loop.

    When `ready` is False, the run pauses with status `env_setup_required` so
    zero LLM tokens are wasted on a broken environment.
    """

    ready: bool
    command: list[str]
    exit_code: int
    output: str = ""
    action_required: str | None = None
