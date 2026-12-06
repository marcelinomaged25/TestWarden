# TestWarden

An agent that generates tests from a language-neutral and level-neutral core.
It resolves a repository's runtime environment via a 3-tier `EnvironmentResolver`
with a fail-fast preflight check, parses code into a function table, mines git
history for risk signals, measures baseline coverage, then runs a bounded agent
loop inside isolated workers: plan, generate, static & semantic verify, run in a
locked-down Docker sandbox, enforce acceptance (`coverage delta > 0` +
non-trivial assertions), verify stability across 3 clean container reruns, and
hold accepted tests behind a Human Review Gate before Draft PR export.

Report: `TestWarden-Project-Report` (sections referenced below).
Interactive architecture & run-flow diagrams: `docs/architecture.html`.

## Phase 1 Scope (Current Term)

Phase 1 implements the **Python + `pytest` + `unit` (`behavior`)** vertical
slice directly inside the full-vision architecture (same contracts, zero
throwaway code):

- **Active adapters:** `PythonAdapter` (`backend/app/languages/python/`) and
  `UnitLevelAdapter` (`backend/app/levels/unit/`).
- **Environment resolution:** 3-tier hybrid (`Tier 1: testwarden.yaml / UI
  override` -> `Tier 2: existing Dockerfile` -> `Tier 3: Python lockfile
  heuristics`) + fail-fast `preflight_check` (`pytest --collect-only`) before
  any LLM spend. See `docs/testwarden.example.yaml`.
- **Quality gates:** bounded 3-attempt budget (including static/import repairs),
  per-target `evaluate_acceptance` **before** 3x flaky reruns, and mandatory
  Human Review Gate (`needs_human_review = True` -> Draft PR).
- **Deferred (seams already in place):** `mutmut` Mutation Testing Quality Gate
  (Phase 2, unit-only), `integration` + Docker Compose (Phase 3), `regression`
  (Phase 4), `property_based` & `contract` (Phase 5), `e2e` + standalone
  scanners `k6` / `Semgrep` (Phase 6), and `JavaAdapter` / `TypeScriptAdapter`
  (Phase 7; see `backend/app/languages/README.md`).

## Layout and the eight work streams

The streams of report 7.3 run in parallel. Their shared contracts are the typed
models in `backend/app/db`, the language adapter interface in
`backend/app/languages`, the level adapter interface in `backend/app/levels`,
and the environment resolver schema in `backend/app/env`.

| Stream | Scope (report 7.3) | Owns |
| --- | --- | --- |
| 1 Repo, CI, project management | protected main, reviews, Actions, board, compose, onboarding | `.github/`, `docker-compose.yml`, `docker/`, `docs/`, this file |
| 2 Ingestion, AST, env resolver | clone, 3-tier `EnvironmentResolver`, `testwarden.yaml`, tree-sitter, compatibility check | `backend/app/env/`, `backend/app/ingestion/`, `PythonAdapter.parse`/`detect_env`/`install_command`, `UnitLevelAdapter.select_targets` |
| 3 Git mining and risk | fix-commit filter, line-range linking, `risk_profiles`, ranking | `backend/app/mining/` |
| 4 Coverage and mutation | normalisation, four-state join, coverage delta, Phase 2 unit mutation gate | `backend/app/coverage/`, `PythonAdapter.*coverage*`/`*mutation*` |
| 5 Sandbox and Docker | build vs run split, preflight, isolation policy, result normalisation, flaky check | `backend/app/sandbox/`, `UnitLevelAdapter.provision_env`, `docker/sandbox.python.Dockerfile` |
| 6 Agent loop and prompts | bounded loop, `PromptComposer`, acceptance gate, tiered model routing | `backend/app/agent/`, `backend/app/levels/`, `PythonAdapter.prompt_pack`/`static_check` |
| 7 Backend API, workers, storage, DB | FastAPI thin API, Redis/RQ worker, SSE events, `ArtifactStore`, models, migrations | `backend/app/main.py`, `backend/app/routers/`, `backend/app/worker/`, `backend/app/storage/`, `backend/app/db/`, `backend/alembic/` |
| 8 Frontend, external evaluation, docs | React dashboard, external offline evaluation CLI, report numbers | `frontend/`, `evaluation/` |

## Repository layout

```
.github/workflows/ci.yml    CI: ruff, pytest, language boundary check (Appendix H)
docker/                     sandbox.python.Dockerfile (Appendix D), api.Dockerfile
docs/                       architecture.html (interactive diagrams), testwarden.example.yaml
evaluation/                 external offline CLI / CI benchmark harness (outside backend/app)
backend/
  app/
    main.py                 thin FastAPI app, /health, routers
    config.py               settings: models, caps, limits, Redis, artifact root
    routers/                REST API + SSE stream + Human Review Gate (auth, projects, runs, languages, levels)
    env/                    3-tier EnvironmentResolver, testwarden.yaml schema, preflight contract
    ingestion/              clone, parse, compatibility (6.1)
    mining/                 git history, risk score, priority queue (6.2, 6.3)
    coverage/               measurement and the four-state join (6.4)
    agent/                  orchestrator, bounded loop, model routing, cost (5.3, 6.5)
    levels/                 LevelAdapter protocol, PromptComposer, FixtureHook, UnitLevelAdapter
    sandbox/                Docker build/preflight/run lifecycle and result normalisation (6.6)
    languages/              LanguageAdapter protocol, multi-lang registry, PythonAdapter (8.3)
    worker/                 Redis + RQ job queue, SSE event bus, isolated worker entrypoint
    storage/                ArtifactStore protocol + Phase 1 LocalArtifactStore
    db/                     SQLAlchemy models (8 tables including env_configs) (6.8)
  alembic/                  migrations; 0001 initial schema, 0002 Phase 1 architecture alignment
  tests/                    pytest suite, runs in CI
  requirements.txt
frontend/                   React dashboard placeholder
docker-compose.yml          local PostgreSQL, Redis, thin API, and isolated Worker
```

Everything except the health route, `/languages`, `/levels`, the registries,
and the risk formulas is a skeleton: functions raise `NotImplementedError` with
a docstring naming the owning stream.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
docker compose up -d db redis
cd backend && alembic upgrade head
uvicorn app.main:app --reload       # from backend/ (thin REST + SSE API)
python -m app.worker.main           # from backend/ (isolated RQ worker)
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
  `testwarden.languages` and `testwarden.levels` entry-point groups.
- Use only public or synthetic repos and sanitized snippets with free-tier
  LLM APIs. Never send private code or secrets.
