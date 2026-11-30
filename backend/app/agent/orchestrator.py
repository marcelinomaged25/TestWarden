"""Run orchestrator (Sections 5.3, 6.5).

Executes a run end to end: analysis (ingestion, mining, coverage), building
the ranked queue, driving the agent loop over it, mutation scoring, and the
final report. Stops generating when the cost cap is reached, marks the
remaining functions skipped, and finalises the run with the metrics so far
(Section 6.5.2).
"""

from app.agent.context import TestRecord


class RunOrchestrator:
    """Coordinates ingestion, mining, coverage, the loop and reporting."""

    async def execute_run(self, run_id: str) -> None:
        """Execute one run record end to end (Section 5.3). Owned by stream 7."""
        raise NotImplementedError("RunOrchestrator.execute_run: implement per Sections 5.3, 6.5 (stream 7)")

    async def run_queue(self, run_id: str, queue: list[str]) -> list[TestRecord]:
        """Drive the agent loop over the ranked function queue (Section 6.3)."""
        raise NotImplementedError("RunOrchestrator.run_queue: implement per Section 6.5 (streams 6, 7)")

    def finalize_run(self, run_id: str) -> None:
        """Measure coverage after, run mutation scoring, write the report.

        Sections 6.4 (coverage_after), 6.7 (mutation score) and the report
        endpoint of Section 6.9. Owned by streams 4 and 7.
        """
        raise NotImplementedError("RunOrchestrator.finalize_run: implement per Sections 6.4, 6.7 (streams 4, 7)")
