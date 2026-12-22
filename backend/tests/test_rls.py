from sqlalchemy import text


def test_every_public_table_has_row_level_security(db_session):
    """Supabase exposes the public schema, so a table without RLS is open to anyone with the anon key."""
    tables = dict(
        db_session.execute(
            text(
                "SELECT relname, relrowsecurity FROM pg_class "
                "WHERE relnamespace = 'public'::regnamespace AND relkind IN ('r', 'p')"
            )
        ).all()
    )
    assert "card_translations" in tables  # guards against an empty query passing

    missing = sorted(name for name, enabled in tables.items() if not enabled)
    assert not missing, (
        f"Tables without RLS: {missing}. In the migration that creates each table, add "
        "op.execute('ALTER TABLE <table> ENABLE ROW LEVEL SECURITY') after op.create_table()."
    )
