"""Enable row level security on every table in the public schema

Supabase exposes the public schema through its Data API, so a table without RLS can be read and
written with the public anon key. The backend connects as the table owner, which bypasses RLS, so
no policies are needed.

Revision ID: e4a6c8d0f2b3
Revises: c3f5a7b9d1e2
Create Date: 2026-12-23 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'e4a6c8d0f2b3'
down_revision: Union[str, Sequence[str], None] = 'c3f5a7b9d1e2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Enable RLS where it is still off; tables that already have it (PROD) are not touched or locked."""
    op.execute(
        """
        DO $$
        DECLARE
            tbl regclass;
        BEGIN
            FOR tbl IN
                SELECT oid FROM pg_class
                WHERE relnamespace = 'public'::regnamespace
                  AND relkind IN ('r', 'p')
                  AND NOT relrowsecurity
            LOOP
                EXECUTE format('ALTER TABLE %s ENABLE ROW LEVEL SECURITY', tbl);
            END LOOP;
        END $$;
        """
    )


def downgrade() -> None:
    """Keep RLS on: turning it off would expose the tables, and which ones had it before is unknown."""
