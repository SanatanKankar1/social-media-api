"""add foreign key

Revision ID: 2010e2e55d2e
Revises: c48396408b38
Create Date: 2026-12-15 14:01:30.163842

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2010e2e55d2e'
down_revision: Union[str, Sequence[str], None] = 'c48396408b38'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("fastapi_posts", sa.Column("owner_id", sa.Integer(), nullable=False))
    op.create_foreign_key(
        "post_users_fk",
        source_table="fastapi_posts",
        referent_table="users",
        local_cols=["owner_id"],
        remote_cols=["id"],
        ondelete="CASCADE",
    )

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("post_users_fk",table_name="fastapi_posts")
    op.drop_table("fastapi_posts","owner_id")
