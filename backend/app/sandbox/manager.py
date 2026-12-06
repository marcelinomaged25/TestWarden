"""Sandbox manager: container lifecycle under the isolation policy.

Policy (Sections 5.8, 6.6; run options in Appendix D):
  --network none --read-only --tmpfs /tmp/run:rw,size=64m
  --user 10001:10001 --memory 512m --memory-swap 512m --pids-limit 256
  --cap-drop ALL --security-opt no-new-privileges
  -v <repo>:/work/repo:ro

One container per run, destroyed afterwards; 60 second timeout; a timeout
yields a normalised failure with reason "timeout". Sandbox containers share
no network with the API container and never see its secrets (Section 5.7).
"""

from app.config import settings
from app.env.schema import PreflightResult
from app.languages.base import LanguageAdapter
from app.sandbox.results import RunResult

# Run options applied to every sandbox container (Appendix D).
RUN_OPTIONS = {
    "network": "none",
    "read_only": True,
    "tmpfs": {"/tmp/run": "rw,size=64m"},
    "user": "10001:10001",
    "memory": f"{settings.sandbox_memory_mb}m",
    "memory_swap": f"{settings.sandbox_memory_mb}m",
    "pids_limit": settings.sandbox_pids_limit,
    "cap_drop": ["ALL"],
    "security_opt": ["no-new-privileges"],
    "repo_mount": ("/work/repo", "ro"),
}


class SandboxManager:
    """Starts, times and tears down one sandbox container per run (Section 6.6)."""

    def run(self, adapter: LanguageAdapter, test_source: str) -> RunResult:
        """Run one generated test for adapter's language and normalise the result.

        Lifecycle (Section 6.6): read image and command from the adapter,
        create the container with RUN_OPTIONS, copy the test into the tmpfs,
        start, wait up to sandbox_timeout_s, collect report files and log,
        destroy the container. Owned by stream 5.
        """
        raise NotImplementedError("SandboxManager.run: implement per Section 6.6 (stream 5)")

    def rerun_clean(self, adapter: LanguageAdapter, test_source: str, times: int = 3) -> bool:
        """Rerun an accepted test in fresh containers for the flaky check.

        A single failure marks the test flaky (Section 6.6, flaky check); the
        reruns also feed the flaky-test report (feature 3, stream 5).
        """
        raise NotImplementedError("SandboxManager.rerun_clean: implement per Section 6.6 (stream 5)")

    def build_image(self, adapter: LanguageAdapter, repo_url: str, build_files_hash: str) -> str:
        """Build Phase (network ON, writable): build or reuse the cached per-repo image.

        One image per target repository and language, cached by a hash of the
        build/config files (Section 6.1). Run Phase later launches from this
        cached image with `--network none`, read-only repo mount, and writable
        `/tmp/run` overlay. Owned by stream 5.
        """
        raise NotImplementedError("SandboxManager.build_image: implement per Section 5.7 (stream 5)")

    def preflight(self, image_tag: str, command: list[str]) -> PreflightResult:
        """Run the fail-fast smoke check (e.g. `pytest --collect-only`) on a built image.

        Executed before entering the agent loop so broken environments fail
        with `env_setup_required` before any LLM tokens are spent. Owned by stream 5.
        """
        raise NotImplementedError("SandboxManager.preflight: implement preflight gate (stream 5)")
