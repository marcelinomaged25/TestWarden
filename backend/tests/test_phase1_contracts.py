"""Skeleton contract tests for env resolver, artifact storage, and worker queue."""

from pathlib import Path

import pytest

from app.env import EnvironmentResolver, TestWardenConfig, load_testwarden_yaml
from app.storage import ArtifactStore, LocalArtifactStore
from app.worker import RunJobQueue


def test_testwarden_config_defaults():
    cfg = TestWardenConfig()
    assert cfg.language == "python"
    assert cfg.level == "unit"
    assert cfg.test_types == ["behavior"]
    assert cfg.limits.max_attempts == 3
    assert cfg.limits.flaky_reruns == 3


def test_env_resolver_is_skeleton(tmp_path: Path):
    resolver = EnvironmentResolver()
    with pytest.raises(NotImplementedError):
        load_testwarden_yaml(tmp_path)
    with pytest.raises(NotImplementedError):
        resolver.resolve(tmp_path)


def test_storage_and_worker_are_skeletons(tmp_path: Path):
    store = LocalArtifactStore(tmp_path)
    assert isinstance(store, ArtifactStore)
    with pytest.raises(NotImplementedError):
        store.exists("run-1", "logs/test.log")

    queue = RunJobQueue("redis://localhost:6379/0")
    with pytest.raises(NotImplementedError):
        queue.enqueue_run("run-1")
