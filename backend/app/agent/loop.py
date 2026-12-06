"""The agent loop (Sections 6.5, 7.4.2 — updated architecture).

Bounded loop per target, neutral to language and level:
1. Plan cases (`LevelAdapter.plan_cases`).
2. Generate test via `PromptComposer` (`level_prompt_rules` + `LanguageAdapter.prompt_pack`).
3. Static & semantic check (`LanguageAdapter.static_check` against real env/compiler).
   Failures ARE charged to MAX_ATTEMPTS (preventing infinite retry loops); if
   attempts run out, mark failed and advance to the next target (no dead end).
4. Provision env, run `FixtureHook` (if any), and execute in sandbox/runtime.
5. Parse run + compute per-target coverage delta.
6. Acceptance gate (`LevelAdapter.evaluate_acceptance`: pass + non-trivial
   assertions + coverage_delta > 0) runs BEFORE flaky checks. Failures repair
   with escalated strong model up to MAX_ATTEMPTS; exhaustion marks failed and
   advances to the next target.
7. Flaky check: 3 clean container reruns ONLY on accepted tests. Instability
   discards as flaky and advances to the next target.
8. Store accepted test flagged `needs_human_review = True` (Oracle-problem
   safeguard; exported as Draft PR only after human approval).
"""

from __future__ import annotations

from app.agent.context import RunContext, TestRecord
from app.config import settings
from app.languages.base import FunctionDef, LanguageAdapter
from app.levels import LevelAdapter, level_registry

MAX_ATTEMPTS = settings.max_attempts
FLAKY_RERUNS = settings.flaky_reruns


async def run_function(
    fn: FunctionDef,
    adapter: LanguageAdapter,
    ctx: RunContext,
    level: LevelAdapter | None = None,
) -> TestRecord:
    """Run the bounded plan/generate/check/run/acceptance/flaky loop for one target.

    Defaults `level` to `level_registry.get(ctx.level)` (Phase 1: unit).
    Owned by stream 6.
    """
    _ = level or level_registry.get(ctx.level)
    raise NotImplementedError("run_function: implement bounded Phase 1 loop (stream 6)")
