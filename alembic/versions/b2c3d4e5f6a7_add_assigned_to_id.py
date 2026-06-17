"""add assigned_to_id to tasks

Revision ID: b2c3d4e5f6a7
Revises: e9ca1b5190ed
Create Date: 2026-06-17 02:15:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b2c3d4e5f6a7'
down_revision: Union[str, None] = 'e9ca1b5190ed'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('tasks', sa.Column('assigned_to_id', sa.Integer(), nullable=True))
    # BUG: references 'user.id' (singular) but the real table is
    # named 'users' (plural, see app/models/user.py __tablename__).
    op.create_foreign_key(
        'fk_tasks_assigned_to_id_user',
        'tasks', 'user',
        ['assigned_to_id'], ['id'],
    )


def downgrade() -> None:
    op.drop_constraint('fk_tasks_assigned_to_id_user', 'tasks', type_='foreignkey')
    op.drop_column('tasks', 'assigned_to_id')
