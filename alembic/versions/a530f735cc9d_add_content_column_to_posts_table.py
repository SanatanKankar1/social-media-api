"""add content column to posts table

Revision ID: a530f735cc9d
Revises: 0dcca839f9a8
Create Date: 2026-12-14 04:35:07.742888

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a530f735cc9d'
down_revision: Union[str, Sequence[str], None] = '0dcca839f9a8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("fastapi_posts", sa.Column("content", sa.String(), nullable=False))



def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("fastapi_posts","content")
