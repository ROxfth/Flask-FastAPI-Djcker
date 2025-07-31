"""Merge conflict

Revision ID: 60711ad32cf3
Revises: c346ca312e32, 5756937450cc
Create Date: 2025-07-31 16:06:07.299829

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '60711ad32cf3'
down_revision: Union[str, Sequence[str], None] = ('c346ca312e32', '5756937450cc')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
