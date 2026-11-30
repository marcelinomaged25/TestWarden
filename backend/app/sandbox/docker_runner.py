"""Low-level Docker SDK wrapper used by SandboxManager (Section 6.6).

Exists so stream 5 can swap or fake the Docker client in tests without
touching the manager's lifecycle logic.
"""

import docker


class DockerRunner:
    """Thin wrapper over docker.DockerClient applying the sandbox policy."""

    def __init__(self) -> None:
        self._client = docker.from_env()

    def create_container(self, image: str, command: list[str], options: dict):
        """Create (not start) one container with the policy options of Appendix D."""
        raise NotImplementedError("DockerRunner.create_container: implement per Section 6.6 (stream 5)")

    def collect_reports(self, container, tmp_dir: str) -> dict:
        """Copy report files and logs out of a finished container's tmpfs."""
        raise NotImplementedError("DockerRunner.collect_reports: implement per Section 6.6 (stream 5)")
