"""Redis + RQ background job queue and SSE event bus contracts.

FastAPI stays thin and never executes long-running Docker/LLM jobs inline.
Instead, POST /projects/{id}/runs enqueues a job here, isolated workers
execute RunOrchestrator.execute_run, and progress events stream to the
dashboard over SSE via Redis pub/sub.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class RunEvent:
    """One structured progress event streamed over GET /runs/{id}/events (SSE)."""

    run_id: str
    event_type: str  # e.g. env_resolved, preflight_failed, target_started, test_accepted, run_completed
    payload: dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class RunJobQueue:
    """Queue and pub/sub facade backed by Redis + RQ (single worker in Phase 1)."""

    def __init__(self, redis_url: str) -> None:
        self.redis_url = redis_url

    def enqueue_run(self, run_id: str) -> str:
        """Enqueue RunOrchestrator.execute_run(run_id) and return the job id.

        Owned by stream 7.
        """
        raise NotImplementedError("RunJobQueue.enqueue_run: enqueue job on Redis/RQ (stream 7)")

    def cancel_run(self, run_id: str) -> bool:
        """Request cancellation of a queued or active run job. Owned by stream 7."""
        raise NotImplementedError("RunJobQueue.cancel_run: cancel RQ job (stream 7)")

    def publish_event(self, event: RunEvent) -> None:
        """Publish a progress event for SSE subscribers on channel `run:<run_id>`.

        Owned by stream 7.
        """
        raise NotImplementedError("RunJobQueue.publish_event: publish SSE event to Redis pub/sub (stream 7)")

    def job_status(self, job_id: str) -> str:
        """Return the current RQ job state (queued, started, finished, failed).

        Owned by stream 7.
        """
        raise NotImplementedError("RunJobQueue.job_status: fetch RQ job status (stream 7)")
