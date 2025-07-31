"""Add patronomic column

Revision ID: 5756937450cc
Revises: c346ca312e32
Create Date: 2025-07-31 13:21:09.114257

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5756937450cc'
down_revision: Union[str, Sequence[str], None] = '099340e8ca99'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('user', sa.Column('patronomic', sa.String(length=50), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('user', 'patronomic')
