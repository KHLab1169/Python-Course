"""add priority to todos

Revision ID: 3f2a1c9d8b7e
Revises: 1a2b3c4d5e6f

Steps that produced this file:
    alembic init migrations
    # alembic.ini:        sqlalchemy.url = sqlite:///todos.db
    # migrations/env.py:  from main import Base; target_metadata = Base.metadata
    # add to the Todo model:
    #     priority: Mapped[str] = mapped_column(String(10), default="normal", server_default="normal")
    alembic revision --autogenerate -m "add priority to todos"
    # read and edit the generated file (autogenerate is a draft, not the truth)
    alembic upgrade head
    alembic downgrade -1 && alembic upgrade head   # prove it reverses cleanly
"""
import sqlalchemy as sa
from alembic import op

revision = "3f2a1c9d8b7e"
down_revision = "1a2b3c4d5e6f"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # 1. Add the column as nullable so existing rows stay valid.
    op.add_column("todos", sa.Column("priority", sa.String(10), nullable=True))
    # 2. Backfill existing rows.
    op.execute("UPDATE todos SET priority = 'normal' WHERE priority IS NULL")
    # 3. Tighten the constraint. Batch mode rebuilds the table, which SQLite needs.
    with op.batch_alter_table("todos") as batch:
        batch.alter_column("priority", existing_type=sa.String(10),
                           nullable=False, server_default="normal")


def downgrade() -> None:
    with op.batch_alter_table("todos") as batch:
        batch.drop_column("priority")
