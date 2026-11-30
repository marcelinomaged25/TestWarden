# TestWarden

An agent that generates unit tests for Python repositories. It parses code
into a function table, mines git history for risk signals, measures
coverage, then loops: plan, generate a test, run it in a locked-down Docker
sandbox, repair on failure (at most three attempts), and record everything
in PostgreSQL. Report: `TestWarden-Project-Report` (sections referenced
below).

This term's scope is Python and pytest only. Java and TypeScript adapters
are next term (see `backend/app/languages/README.md`).

## Layout and the eight work streams

The streams of report 7.3 run in parallel. Their contracts are the typed
models in `backend/app/db` and the adapter interface in
`backend/app/languages`; do not change those without talking to the other
streams.

| Stream | Scope (report 7.3) | Owns |
| --- | --- | --- |
| 1 Repo, CI, project management | protected main, reviews, Actions, board, compose, onboarding | `.github/`, `docker-compose.yml`, `docker/`, this file |
| 2 Ingestion and AST | clone, tree-sitter, function table, compatibility check | `backend/app/ingestion/`, `PythonAdapter.parse`/`detect_env`/`install_command` |
| 3 Git mining and risk | fix-commit filter, line-range linking, risk_profiles, ranking | `backend/app/mining/` |
| 4 Coverage and mutation | normalisation, four-state join, mutation modules | `backend/app/coverage/`, `PythonAdapter.*coverage*`/`*mutation*` |
| 5 Sandbox and Docker | images, isolation policy, result normalisation, flaky check | `backend/app/sandbox/`, `docker/sandbox.python.Dockerfile` |
| 6 Agent loop and prompts | plan, generate, repair, import check, model routing, prompt packs | `backend/app/agent/`, `PythonAdapter.prompt_pack`/`static_check` |
| 7 Backend API and database | FastAPI, models, migrations, run/result records, cost columns | `backend/app/main.py`, `backend/app/routers/`, `backend/app/db/`, `backend/alembic/` |
| 8 Frontend, evaluation, docs | React dashboard, evaluation harness, report numbers | `frontend/`, `backend/app/evaluation/` |

## Repository layout (report 7.2)

```
.github/workflows/ci.yml    CI: ruff, pytest, language boundary check (Appendix H)
docker/                     sandbox.python.Dockerfile (Appendix D), api.Dockerfile
backend/
  app/
    main.py                 FastAPI app, /health, routers
    config.py               settings: models, caps, limits (never hard-coded)
    routers/                REST API of report 6.9 (auth, projects, runs, languages)
    ingestion/              clone, parse, compatibility (6.1)
    mining/                 git history, risk score, priority queue (6.2, 6.3)
    coverage/               measurement and the four-state join (6.4)
    agent/                  orchestrator, loop, model routing, cost (5.3, 6.5)
    sandbox/                container lifecycle and result normalisation (6.6)
    languages/              LanguageAdapter protocol, registry, PythonAdapter (8.3)
    db/                     SQLAlchemy models for the seven tables (6.8)
    evaluation/             metrics harness (ch. 10)
  alembic/                  migrations; 0001 creates the schema (Appendix F)
  tests/                    pytest suite, runs in CI
  requirements.txt
frontend/                   React dashboard placeholder (phase 2)
docker-compose.yml          local PostgreSQL and API (5.7)
```

Everything except the health route, the languages list and the risk formulas
is a skeleton: functions raise `NotImplementedError` with a docstring naming
the report section that defines them and the stream that owns them.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
docker compose up -d db
cd backend && alembic upgrade head
uvicorn app.main:app --reload   # from backend/
```

Run the checks exactly as CI does, from the repository root:

```bash
ruff check backend
pytest backend/tests -q
```

The PostgreSQL credentials in `docker-compose.yml` are development defaults
for local use only; the ports bind to `127.0.0.1`.

## Workflow

- `main` is protected: work on `feature/*` branches and open a pull request;
  one review required.
- CI runs ruff, pytest and the language boundary check on every PR.
- The boundary check keeps Java/TypeScript tool names out of the core
  (`backend/app` outside `languages/`). Adapters plug in through the
  `testwarden.languages` entry-point group (report 8.3.2).
- Use only public or synthetic repos and sanitized snippets with free-tier
  LLM APIs. Never send private code or secrets.
