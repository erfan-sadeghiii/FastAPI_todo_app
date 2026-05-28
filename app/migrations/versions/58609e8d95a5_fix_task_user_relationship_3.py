"""fix_task_user_relationship_3

Revision ID: 58609e8d95a5
Revises: 33bb6a541df2
Create Date: 2026-05-28 17:32:16.237579

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '58609e8d95a5'
down_revision: Union[str, Sequence[str], None] = '33bb6a541df2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
