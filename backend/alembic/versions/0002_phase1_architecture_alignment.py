"""Phase 1 architecture alignment: env_configs, run levels/preflight, review gates.

Revision ID: 0002_phase1_arch
Revises: 0001_initial
Create Date: 2026-12-07

"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision: str = "0002_phase1_arch"
down_revision: str | None = "0001_initial"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUN_STATES = ("queued", "resolving_env", "env_setup_required", "running", "completed", "failed", "cancelled")
REVIEW_STATES = ("pending", "approved", "rejected")


def upgrade() -> None:
    op.create_table(
        "env_configs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text("gen_random_uuid()")),
        sa.Column(
            "project_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("projects.id", ondelete="CASCADE"),
            unique=True,
            nullable=False,
        ),
        sa.Column("resolution_tier", sa.Text()),
        sa.Column("config_yaml", sa.Text()),
        sa.Column("override_json", sa.JSON()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )

    op.add_column("runs", sa.Column("level", sa.Text(), nullable=False, server_default="unit"))
    op.add_column(
        "runs",
        sa.Column("test_types", sa.JSON(), nullable=False, server_default=sa.text("'[\"behavior\"]'::json")),
    )
    op.add_column("runs", sa.Column("env_resolution_tier", sa.Text()))
    op.add_column("runs", sa.Column("env_error", sa.Text()))
    op.create_check_constraint("ck_runs_status", "runs", f"status IN {RUN_STATES!r}")

    op.add_column("generated_tests", sa.Column("level", sa.Text(), nullable=False, server_default="unit"))
    op.add_column("generated_tests", sa.Column("test_type", sa.Text(), nullable=False, server_default="behavior"))
    op.add_column("generated_tests", sa.Column("coverage_delta", sa.Float()))
    op.add_column(
        "generated_tests",
        sa.Column("needs_human_review", sa.Boolean(), nullable=False, server_default=sa.text("true")),
    )
    op.add_column("generated_tests", sa.Column("review_status", sa.Text(), nullable=False, server_default="pending"))
    op.create_check_constraint(
        "ck_generated_tests_review_status",
        "generated_tests",
        f"review_status IN {REVIEW_STATES!r}",
    )


def downgrade() -> None:
    op.drop_constraint("ck_generated_tests_review_status", "generated_tests", type_="check")
    op.drop_column("generated_tests", "review_status")
    op.drop_column("generated_tests", "needs_human_review")
    op.drop_column("generated_tests", "coverage_delta")
    op.drop_column("generated_tests", "test_type")
    op.drop_column("generated_tests", "level")

    op.drop_constraint("ck_runs_status", "runs", type_="check")
    op.drop_column("runs", "env_error")
    op.drop_column("runs", "env_resolution_tier")
    op.drop_column("runs", "test_types")
    op.drop_column("runs", "level")

    op.drop_table("env_configs")
