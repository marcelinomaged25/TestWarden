"""Artifact storage contract and Phase 1 LocalArtifactStore skeleton.

Stores large run artifacts outside PostgreSQL: cloned repositories, full
execution logs, coverage JSON/XML reports, and generated test files.
Phase 1 uses a local mounted volume (`settings.artifact_root`); later phases
can swap in an S3/MinIO implementation behind the same ArtifactStore protocol.
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol, runtime_checkable


@runtime_checkable
class ArtifactStore(Protocol):
    """Storage backend contract for large run artifacts."""

    def artifact_path(self, run_id: str, relative_key: str) -> Path: ...
    def save_text(self, run_id: str, relative_key: str, content: str) -> Path: ...
    def read_text(self, run_id: str, relative_key: str) -> str: ...
    def save_bytes(self, run_id: str, relative_key: str, content: bytes) -> Path: ...
    def exists(self, run_id: str, relative_key: str) -> bool: ...


class LocalArtifactStore:
    """Phase 1 filesystem-backed ArtifactStore skeleton rooted at `root`."""

    def __init__(self, root: Path) -> None:
        self.root = Path(root)

    def artifact_path(self, run_id: str, relative_key: str) -> Path:
        """Resolve a safe path within `<root>/<run_id>/<relative_key>`. Owned by stream 7."""
        raise NotImplementedError("LocalArtifactStore.artifact_path: implement per Phase 1 (stream 7)")

    def save_text(self, run_id: str, relative_key: str, content: str) -> Path:
        """Write a UTF-8 text artifact (log, coverage report, test file). Owned by stream 7."""
        raise NotImplementedError("LocalArtifactStore.save_text: implement per Phase 1 (stream 7)")

    def read_text(self, run_id: str, relative_key: str) -> str:
        """Read a UTF-8 text artifact. Owned by stream 7."""
        raise NotImplementedError("LocalArtifactStore.read_text: implement per Phase 1 (stream 7)")

    def save_bytes(self, run_id: str, relative_key: str, content: bytes) -> Path:
        """Write a binary artifact (archive/export bundle). Owned by stream 7."""
        raise NotImplementedError("LocalArtifactStore.save_bytes: implement per Phase 1 (stream 7)")

    def exists(self, run_id: str, relative_key: str) -> bool:
        """Return True if the artifact exists. Owned by stream 7."""
        raise NotImplementedError("LocalArtifactStore.exists: implement per Phase 1 (stream 7)")
