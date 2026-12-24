# Security Model

A small public web app that stores vocabulary progress. This page says what is worth protecting, what is accepted on purpose, and what can be changed freely, so nobody has to guess or assume the worst case.

## What we protect
- **Accounts**: email, name, avatar and Google ID in `users`; each person's review history and deck settings.
- **Secrets**: `DATABASE_URL`, `SECRET_KEY`, `GOOGLE_CLIENT_SECRET`, R2 credentials.
- **Production data**: the PROD database and the R2 media bucket.

This repository is public, so everything committed here (docs, fixtures, migrations, logs) is published.

## Who could cause harm
- Anyone on the internet calling the API, or Supabase's Data API with the public anon key.
- Someone who gets hold of a user's token or a deployment secret.
- A mistake in a migration or a data import against PROD.

## Boundaries

| Boundary | Enforced by |
|---|---|
| Every public table has row level security on | migration `e4a6c8d0f2b3`, `backend/tests/test_rls.py` |
| Personal data is read and written for the user in the token, never for an ID in the request | `get_current_user_id` / `get_current_user` in `backend/dabia/api/deps.py` |
| An invalid or expired token gets a 401 | `backend/dabia/api/deps.py` |
| Sign-in accepts only Google ID tokens issued for our client | `backend/dabia/api/v1/auth.py` |
| Secrets come from Vercel settings or macOS Keychain, not files | `.ai/architecture.md` section 5 |

`SECRET_KEY` signs the tokens. The default in `core/config.py` is public, so it is for local development only and every deployment must set its own.

## Accepted on purpose
- Requests without a token run as the shared demo user (`00000000-0000-0000-0000-000000000000`). Its progress is not private.
- Decks, languages, card content and media URLs are public.
- CORS allows every origin: the API uses bearer tokens, not cookies.

## Ask Eric first
- Changing or deleting PROD data by hand, rotating secrets, or spending money.
- Collecting new personal data, or sending user data to another service.
- Loosening a boundary in the table above.

## Change freely
Everything else: internal refactors, UI, tests, docs, and new endpoints that follow the boundaries. A new endpoint that touches personal data needs a test that one user cannot see another user's data. A new table needs RLS in the migration that creates it.
