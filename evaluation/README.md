# External Evaluation Harness

This package lives **outside** `backend/app/` because it is an offline CLI / CI
benchmarking tool, not part of the production FastAPI service.

## Phase 1 Scope

- Drive 3 pinned public Python repositories against the running TestWarden API
  (`http://127.0.0.1:8000`) via `python -m evaluation.cli`.
- Expand to 5–8 public repositories as additional levels and languages land.
