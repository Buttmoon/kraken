"""create_video_table

Revision ID: 9aa4166257d2
Revises: 
Create Date: 2024-02-09 21:18:00.114383

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9aa4166257d2'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        'video',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('url', sa.String),
        sa.Column('tag', sa.String, nullable=True),
        sa.Column('youtube_id', sa.String, nullable=True)
    )


def downgrade():
    op.drop_table('video')
