"""create posts table

Revision ID: 0dcca839f9a8
Revises: 
Create Date: 2026-12-14 03:55:45.215596

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0dcca839f9a8'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "fastapi_posts",
        sa.Column("id", sa.Integer(), nullable=False, primary_key=True),
        sa.Column("title", sa.String(), nullable=False) ,     
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("fastapi_posts")
