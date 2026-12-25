"""add last few coloumsto post table

Revision ID: a07069924f08
Revises: 2010e2e55d2e
Create Date: 2026-12-15 14:05:37.279195

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a07069924f08'
down_revision: Union[str, Sequence[str], None] = '2010e2e55d2e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("fastapi_posts", sa.Column("published", sa.Boolean(),
                  nullable=False, server_default="TRUE"))
    op.add_column("fastapi_posts", sa.Column("created_at", sa.TIMESTAMP(timezone=True),
                  nullable=False, server_default=sa.text("now()")))



def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("fastapi_posts","published")
    op.drop_column("fastapi_posts","created_at")

