# Level Adapters

Every test level (`unit`, `integration`, `e2e`) implements `LevelAdapter` in
`base.py` and plugs into `level_registry` (`registry.py`).

## Phase 1 Scope

- **`unit/` (`UnitLevelAdapter`)**: Active in Phase 1. Targets isolated functions
  and methods in `docker_sandbox` with `behavior` characterization tests and
  enforces `evaluate_acceptance` (`passed` + `coverage_delta > 0` + non-trivial
  assertions) before the 3x flaky reruns.

## Planned Future Levels

- **`integration/` (Phase 3)**: Route/service targets running against
  `docker_compose` (app + DB) with `FixtureHook` seeding/cleanup.
- **`e2e/` (Phase 6 / LATER)**: Browser user flows against `preview`.

## Taxonomy Note

`mutation` testing is a **Quality Gate** (Phase 2, unit-level only) applied to
accepted tests — **not** a generated test type. Valid test types are
`behavior`, `regression`, `property_based`, and `contract`.
