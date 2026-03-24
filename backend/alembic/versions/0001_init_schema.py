"""init schema

Revision ID: 0001
Revises:
Create Date: 2026-03-24
"""

from alembic import op
import sqlalchemy as sa


revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def _timestamps(table):
    table.append_column(sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    table.append_column(sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))


def upgrade() -> None:
    op.create_table(
        "organizations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    common_tables = [
        "developer_users",
        "projects",
        "api_keys",
        "end_users",
        "user_contact_methods",
        "voice_enrollments",
        "voice_samples",
        "voiceprints",
        "auth_attempts",
        "otp_challenges",
        "devices",
        "risk_flags",
        "workflow_sessions",
        "workflow_messages",
        "workflow_submissions",
        "audit_logs",
        "usage_records",
    ]

    for name in common_tables:
        op.create_table(
            name,
            sa.Column("id", sa.String(36), primary_key=True),
            sa.Column("organization_id", sa.String(36), sa.ForeignKey("organizations.id"), nullable=True),
            sa.Column("payload", sa.JSON(), nullable=True),
            sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
            sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        )


def downgrade() -> None:
    for name in [
        "usage_records",
        "audit_logs",
        "workflow_submissions",
        "workflow_messages",
        "workflow_sessions",
        "risk_flags",
        "devices",
        "otp_challenges",
        "auth_attempts",
        "voiceprints",
        "voice_samples",
        "voice_enrollments",
        "user_contact_methods",
        "end_users",
        "api_keys",
        "projects",
        "developer_users",
        "organizations",
    ]:
        op.drop_table(name)
