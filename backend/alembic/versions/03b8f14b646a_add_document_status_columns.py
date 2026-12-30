"""add document status columns

Revision ID: 03b8f14b646a
Revises: bdd1fdaa39e8
Create Date: 2026-12-30 09:37:39.044730

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '03b8f14b646a'
down_revision: Union[str, Sequence[str], None] = 'bdd1fdaa39e8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _columns():
    insp = sa.inspect(op.get_bind())
    return {c["name"] for c in insp.get_columns("documents")}


def upgrade() -> None:
    cols = _columns()

    if "status" not in cols:
        op.add_column(
            "documents",
            sa.Column("status", sa.String(20), nullable=False, server_default="ready"),
        )
    op.execute(
        "UPDATE documents SET status = 'ready' "
        "WHERE status NOT IN ('queued','processing','ready','failed')"
    )
    op.alter_column("documents", "status", server_default="queued")

    if "error_message" not in cols:
        op.add_column("documents", sa.Column("error_message", sa.Text(), nullable=True))
    if "page_count" not in cols:
        op.add_column("documents", sa.Column("page_count", sa.Integer(), nullable=True))
    if "processing_started_at" not in cols:
        op.add_column(
            "documents",
            sa.Column("processing_started_at", sa.DateTime(timezone=True), nullable=True),
        )

    op.create_check_constraint(
        "ck_documents_status",
        "documents",
        "status IN ('queued','processing','ready','failed')",
    )


def downgrade() -> None:
    op.drop_constraint("ck_documents_status", "documents", type_="check")
    op.drop_column("documents", "processing_started_at")
    op.drop_column("documents", "error_message")