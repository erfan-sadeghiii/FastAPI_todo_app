"""fix_task_user_relationship_2

Revision ID: 33bb6a541df2
Revises: 42b250c332ba
Create Date: 2026-05-28 17:18:42.786073

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '33bb6a541df2'
down_revision: Union[str, Sequence[str], None] = '42b250c332ba'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
