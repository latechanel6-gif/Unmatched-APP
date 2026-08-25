"""create heroes table

Revision ID: 108ed9bb4caf
Revises:
Create Date: 2026-08-22 22:05:15.658335

"""

from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = "108ed9bb4caf"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""


def downgrade() -> None:
    """Downgrade schema."""
