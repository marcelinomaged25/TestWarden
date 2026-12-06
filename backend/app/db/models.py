"""SQLAlchemy models for the seven tables of Section 6.8 and Appendix F.

Primary keys are uuids so workers can generate identifiers without
coordination. risk_profiles is a separate one-to-one table so mining can be
re-run without touching function rows.
"""

import uuid
from datetime import datetime

from sqlalchemy import (
    JSON,
    Boolean,
    CheckConstraint,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    Numeric,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

COVERAGE_STATES = ("uncovered", "partial", "covered", "unknown", "not_counted")
RUN_STATES = ("queued", "resolving_env", "env_setup_required", "running", "completed", "failed", "cancelled")
TEST_STATES = ("queued", "running", "accepted", "failed", "flaky", "skipped")
REVIEW_STATES = ("pending", "approved", "rejected")


class User(Base):
    """A registered user (Section 6.8). Passwords are salted hashes."""

    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(Text, unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    full_name: Mapped[str] = mapped_column(Text, nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    projects: Mapped[list["Project"]] = relationship(back_populates="user")


class Project(Base):
    """A target repository. language selects the adapter (Section 8.3.2)."""

    __tablename__ = "projects"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    repo_url: Mapped[str] = mapped_column(Text, nullable=False)
    default_branch: Mapped[str] = mapped_column(Text, nullable=False, default="main")
    language: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)

    user: Mapped["User"] = relationship(back_populates="projects")
    env_config: Mapped["EnvConfig | None"] = relationship(back_populates="project", cascade="all, delete-orphan")
    functions: Mapped[list["Function"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    runs: Mapped[list["Run"]] = relationship(back_populates="project", cascade="all, delete-orphan")


class EnvConfig(Base):
    """One-to-one Tier 1 / resolved environment configuration per project."""

    __tablename__ = "env_configs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    resolution_tier: Mapped[str | None] = mapped_column(Text)
    config_yaml: Mapped[str | None] = mapped_column(Text)
    override_json: Mapped[dict | None] = mapped_column(JSON)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    project: Mapped["Project"] = relationship(back_populates="env_config")


class Function(Base):
    """One parsed function or method; the common key for every later step (Section 6.1)."""

    __tablename__ = "functions"
    __table_args__ = (
        CheckConstraint(f"is_covered IN {COVERAGE_STATES!r}", name="ck_functions_is_covered"),
    )

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    file_path: Mapped[str] = mapped_column(Text, nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)  # qualified, e.g. Order.apply_coupon
    start_line: Mapped[int] = mapped_column(Integer, nullable=False)
    end_line: Mapped[int] = mapped_column(Integer, nullable=False)
    body_start_line: Mapped[int] = mapped_column(Integer, nullable=False)
    complexity: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    is_covered: Mapped[str] = mapped_column(Text, nullable=False, default="unknown")

    project: Mapped["Project"] = relationship(back_populates="functions")
    risk_profile: Mapped["RiskProfile | None"] = relationship(back_populates="function", cascade="all, delete-orphan")


class RiskProfile(Base):
    """One-to-one mining output per function (Section 6.2)."""

    __tablename__ = "risk_profiles"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    function_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("functions.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    fix_commit_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    last_fix_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    risk_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)

    function: Mapped["Function"] = relationship(back_populates="risk_profile")


class Run(Base):
    """One test-generation run over a project (Sections 5.3, 6.5).

    Also stores the commit SHA and the configuration snapshot so runs are
    reproducible (Section 5.5), plus cost telemetry (Section 6.8).
    """

    __tablename__ = "runs"
    __table_args__ = (CheckConstraint(f"status IN {RUN_STATES!r}", name="ck_runs_status"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    status: Mapped[str] = mapped_column(Text, nullable=False, default="queued")
    level: Mapped[str] = mapped_column(Text, nullable=False, default="unit")
    test_types: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=lambda: ["behavior"])
    env_resolution_tier: Mapped[str | None] = mapped_column(Text)
    env_error: Mapped[str | None] = mapped_column(Text)
    commit_sha: Mapped[str | None] = mapped_column(Text)
    config_snapshot: Mapped[dict | None] = mapped_column(JSON)
    coverage_before: Mapped[float | None] = mapped_column(Float)
    coverage_after: Mapped[float | None] = mapped_column(Float)
    cost_usd: Mapped[float | None] = mapped_column(Numeric(10, 4))
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    project: Mapped["Project"] = relationship(back_populates="runs")
    generated_tests: Mapped[list["GeneratedTest"]] = relationship(back_populates="run", cascade="all, delete-orphan")


class GeneratedTest(Base):
    """One generated test for one function in one run (Section 6.5)."""

    __tablename__ = "generated_tests"
    __table_args__ = (
        CheckConstraint(f"status IN {TEST_STATES!r}", name="ck_generated_tests_status"),
        CheckConstraint(f"review_status IN {REVIEW_STATES!r}", name="ck_generated_tests_review_status"),
    )

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    run_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("runs.id", ondelete="CASCADE"), nullable=False
    )
    function_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("functions.id"), nullable=False)
    level: Mapped[str] = mapped_column(Text, nullable=False, default="unit")
    test_type: Mapped[str] = mapped_column(Text, nullable=False, default="behavior")
    code: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, default="queued")
    attempts: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    coverage_delta: Mapped[float | None] = mapped_column(Float)
    needs_human_review: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    review_status: Mapped[str] = mapped_column(Text, nullable=False, default="pending")
    explanation: Mapped[str | None] = mapped_column(Text)  # feature: explanation summaries (stream 6)
    # Cost telemetry (Section 6.5.2, Section 6.8).
    model: Mapped[str | None] = mapped_column(Text)
    input_tokens: Mapped[int | None] = mapped_column(Integer)
    output_tokens: Mapped[int | None] = mapped_column(Integer)
    cached_tokens: Mapped[int | None] = mapped_column(Integer)
    cost_usd: Mapped[float | None] = mapped_column(Numeric(10, 6))

    run: Mapped["Run"] = relationship(back_populates="generated_tests")
    results: Mapped[list["Result"]] = relationship(back_populates="test", cascade="all, delete-orphan")


class Result(Base):
    """One execution of a generated test, including reruns (Section 6.6, 6.7)."""

    __tablename__ = "results"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    test_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("generated_tests.id", ondelete="CASCADE"), nullable=False
    )
    passed: Mapped[bool] = mapped_column(nullable=False)
    failure_log: Mapped[str | None] = mapped_column(Text)
    mutants_killed: Mapped[int | None] = mapped_column(Integer)
    mutants_total: Mapped[int | None] = mapped_column(Integer)
    executed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    test: Mapped["GeneratedTest"] = relationship(back_populates="results")
