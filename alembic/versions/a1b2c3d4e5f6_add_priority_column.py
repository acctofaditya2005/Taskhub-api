"""add priority column to tasks

Revision ID: a1b2c3d4e5f6
Revises: e9ca1b5190ed
Create Date: 2026-06-17 02:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a1b2c3d4e5f6'
down_revision: Union[str, None] = 'e9ca1b5190ed'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # BUG: adding a NOT NULL column with no server_default to a table
    # that may already contain rows. This will fail against any
    # non-empty 'tasks' table.
    op.add_column('tasks', sa.Column('priority', sa.Integer(), nullable=False))


def downgrade() -> None:
    op.drop_column('tasks', 'priority')
