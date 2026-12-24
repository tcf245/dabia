# Dabia — AI Agent Entry Point

**Dabia** is a minimalist Japanese vocabulary trainer built on a 5-stage Spaced Repetition System (SRS).

Read these files before starting any task:

| File | Purpose |
|---|---|
| `.ai/rules.md` | Behavior rules, TDD workflow, git conventions |
| `.ai/architecture.md` | Tech stack, domain model, critical constraints |
| `.ai/security.md` | Threat model: what to protect, what is accepted on purpose, what can change freely |
| `.ai/ui-design.md` | Color palette, typography, design language |
| `.ai/api-design.md` | API endpoint specifications |
| `.ai/decisions/` | Architecture Decision Records (why, not just what) |
| `.ai/backlog.md` | Parked features and follow-ups |

## Quick Commands

```bash
# Backend
cd backend && uv run uvicorn dabia.main:app --reload

# Frontend
cd frontend && npm run dev

# Tests
bash scripts/test.sh

# Frontend lint and type check (CI runs both)
cd frontend && npm run lint && npx tsc -b
```

## Task Kickoff Checklist (every new task)

Before writing any code:

```bash
# 1-2. Work in your own worktree from the latest master; leave the main checkout
#      and any uncommitted work in it alone (other sessions may be using it)
git fetch origin master
git worktree add ../.admin-runs/dabia-<short-desc> -b <type>/<short-desc> origin/master   # e.g. feat/ fix/ refactor/
cd ../.admin-runs/dabia-<short-desc>
```

Before opening a PR:

```bash
# 3. Run full test suite (frontend + backend) and frontend lint
bash scripts/test.sh                     # must exit 0
(cd frontend && npm run lint)            # must report no problems

# 4. Commit
git commit -m "feat(scope): one concise sentence"

# 5. Open PR
gh pr create --title "<same as commit title>" --body "<brief description of changes and test coverage>"

# 6. After checks pass, squash-merge so master gets one commit per feature
gh pr merge <n> --squash                 # the repo allows squash merges only
```

Rules: coverage must stay ≥ 80%. Do not commit with failing tests.

---

## Rules (full detail in .ai/rules.md)

- All code, comments, commits, and docs must be in **English**
- Communicate with the user in **Chinese**
- Always branch from `master`: `feat/`, `fix/`, `refactor/`
- Never modify existing Alembic migration files
- Any change to SRS logic must update **both** `backend/dabia/core/scheduler.py` and `frontend/src/utils/srs.ts`
