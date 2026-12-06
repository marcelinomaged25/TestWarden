"""Model abstraction, tiered routing and cost accounting (Sections 5.5, 6.5.2).

The development phase uses a free-tier hosted model and a local Ollama model
for prompt experiments. The quality phase escalates only the repair step to
a stronger model after two failed attempts. Prompt caching is on and a hard
spending cap is set from the first day. Model identifiers are configuration
values (app.config.settings), stored with each run, never hard-coded.
"""

from typing import Protocol

from app.languages.base import FunctionDef, PromptPack


class ModelClient(Protocol):
    """One LLM endpoint the loop can call (Section 6.5)."""

    async def plan(self, prompt: str) -> str: ...
    async def write_test(self, pack: PromptPack, fn: FunctionDef, plan: str, feedback: str | None) -> str: ...
    async def fix_imports(self, source: str, issues: list) -> str: ...


class ModelRouter:
    """Picks the model for a step and enforces tiered routing (Section 5.5).

    Uses the cheap default model for initial generation and escalates to the
    stronger model on repair (after `repair_escalation_after_attempts` or when
    the acceptance gate rejects weak assertions / zero coverage delta).
    """

    def pick(self, step: str, attempt: int, weak_acceptance: bool = False) -> ModelClient:
        """Return the client for this step and attempt number. Owned by stream 6."""
        raise NotImplementedError("ModelRouter.pick: implement per Section 5.5 (stream 6)")


class CostLedger:
    """Per-call cost records and the hard caps of Section 6.5.2.

    Each model call records input tokens, output tokens, cached tokens,
    model and price per token. Cost per test and per run come from these
    records. When the run cap or the daily cap is reached the orchestrator
    stops, marks remaining functions skipped, and finalises the run.
    """

    def record(self, run_id: str, model: str, input_tokens: int, output_tokens: int, cached_tokens: int) -> float:
        """Record one call and return its cost. Owned by stream 7."""
        raise NotImplementedError("CostLedger.record: implement per Section 6.5.2 (stream 7)")

    def cap_reached(self, run_id: str) -> bool:
        """True when the run cap or the global daily cap is reached."""
        raise NotImplementedError("CostLedger.cap_reached: implement per Section 6.5.2 (stream 7)")
