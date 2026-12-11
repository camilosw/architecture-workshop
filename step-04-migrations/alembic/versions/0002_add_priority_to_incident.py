"""add priority to incident

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-11 20:36:13.647786

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel  # noqa: F401  (SQLModel column types used in migrations)


# revision identifiers, used by Alembic.
revision: str = '0002'
down_revision: Union[str, Sequence[str], None] = '0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Autogenerate wrote this line WITHOUT server_default. We added it by hand:
    # the incidents that already exist need a value for the new column,
    # otherwise PostgreSQL refuses to add a NOT NULL column.
    op.add_column(
        'incident',
        sa.Column('priority', sqlmodel.sql.sqltypes.AutoString(), nullable=False, server_default='normal'),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('incident', 'priority')
