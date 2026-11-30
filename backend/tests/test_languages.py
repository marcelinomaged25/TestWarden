"""The adapter registry resolves the built-in Python adapter (Section 8.3)."""

import pytest

from app.languages import LanguageAdapter, registry
from app.languages.python import PythonAdapter


def test_python_adapter_registered():
    adapter = registry.get("python")
    assert isinstance(adapter, PythonAdapter)
    assert adapter.id == "python"
    assert adapter.file_extensions == (".py",)
    assert adapter.sandbox_image == "tw-sandbox-python:3.11"


def test_unknown_language_raises():
    with pytest.raises(KeyError):
        registry.get("cobol")


def test_adapter_satisfies_protocol():
    adapter = registry.get("python")
    assert isinstance(adapter, LanguageAdapter)


def test_python_methods_are_skeletons():
    adapter = registry.get("python")
    with pytest.raises(NotImplementedError):
        adapter.test_command("test_x.py")  # type: ignore[arg-type]
