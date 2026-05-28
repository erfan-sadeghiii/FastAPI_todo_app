"""fix_task_user_relationship

Revision ID: 42b250c332ba
Revises: 0262df5adeb8
Create Date: 2026-05-28 17:14:57.847078

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '42b250c332ba'
down_revision: Union[str, Sequence[str], None] = '0262df5adeb8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
