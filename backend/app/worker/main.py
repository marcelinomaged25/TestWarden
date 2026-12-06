"""Standalone RQ worker entrypoint (`python -m app.worker.main`).

Runs isolated from the FastAPI process so long runs (15-60 min) survive API
restarts and never block HTTP/SSE handlers. Phase 1 runs a single worker;
later phases scale horizontally by adding worker replicas.
"""

from __future__ import annotations


def main() -> None:
    """Start the RQ worker listening on the TestWarden runs queue. Owned by stream 7."""
    raise NotImplementedError("worker.main: connect to settings.redis_url and start RQ worker (stream 7)")


if __name__ == "__main__":
    main()
