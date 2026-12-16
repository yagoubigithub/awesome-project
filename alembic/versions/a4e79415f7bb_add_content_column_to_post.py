"""add content column to post

Revision ID: a4e79415f7bb
Revises: ed29c237740f
Create Date: 2026-12-15 15:03:41.695110

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a4e79415f7bb'
down_revision: Union[str, Sequence[str], None] = 'ed29c237740f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))

    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
