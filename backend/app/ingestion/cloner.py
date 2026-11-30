"""Repository cloning (Section 6.1, step 1)."""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class ClonedRepo:
    """A cloned working copy and the commit SHA recorded in the run record."""

    path: Path
    commit_sha: str


def clone_repo(repo_url: str, branch: str, workdir: Path) -> ClonedRepo:
    """Clone the repository at the requested branch into workdir.

    Record the commit SHA in the run record. Re-ingestion of the same commit
    must be idempotent (Section 6.1, steps 1 and 6). Owned by stream 2.
    """
    raise NotImplementedError("clone_repo: implement per Section 6.1 (stream 2)")
