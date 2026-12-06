"""Runtime configuration for TestWarden.

All values come from environment variables (prefix TESTWARDEN_) so that no
model identifier, key or limit is ever hard-coded in the agent (Section 5.5).
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from the environment."""

    model_config = SettingsConfigDict(env_prefix="TESTWARDEN_", env_file=".env")

    database_url: str = "postgresql+psycopg2://testwarden:testwarden@localhost:5432/testwarden"
    redis_url: str = "redis://localhost:6379/0"
    artifact_root: str = "./data/artifacts"

    # Auth (Section 6.9). Replace with a real signing key in deployment.
    auth_secret_key: str = "change-me"
    auth_token_ttl_minutes: int = 60

    # Defaults for Phase 1 (Python + pytest + unit tests).
    default_level: str = "unit"
    default_test_types: list[str] = ["behavior"]

    # Models (Section 5.5). Identifiers are configuration, stored with each run.
    model_default: str = "free-tier-model"
    model_repair_escalation: str = "strong-model"
    repair_escalation_after_attempts: int = 2
    embedding_model: str = "text-embedding-3-small"

    # Agent loop & quality gates (Section 6.5).
    # Static/import repairs are charged to max_attempts to prevent infinite loops.
    max_attempts: int = 3
    flaky_reruns: int = 3
    min_coverage_delta: float = 0.0
    require_human_review: bool = True

    # Cost control (Section 6.5.2). Hard caps from day one.
    cost_cap_per_run_usd: float = 5.0
    cost_cap_per_day_usd: float = 20.0

    # Risk scoring (Section 6.2).
    risk_half_life_days: int = 180

    # Sandbox policy (Section 5.8, Section 6.6, Appendix D).
    sandbox_memory_mb: int = 512
    sandbox_timeout_s: int = 60
    sandbox_pids_limit: int = 256
    sandbox_max_concurrent: int = 4


settings = Settings()
