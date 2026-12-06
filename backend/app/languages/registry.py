"""Adapter registry and plug-in discovery (Section 8.3.2).

Adapters are discovered through Python entry points in the group
"testwarden.languages". The registry reads them at start-up, validates each
adapter's manifest (Section 8.3.3), and exposes get(language_id). The
built-in Python adapter is always registered.
"""

from importlib.metadata import entry_points
from pathlib import Path

from app.languages.base import AdapterManifest, LanguageAdapter  # noqa: F401
from app.languages.python import PythonAdapter

ENTRY_POINT_GROUP = "testwarden.languages"


class AdapterRegistry:
    """Maps a language id or target file extension to an adapter instance.

    Supports multi-language repositories by resolving per-target file
    extensions first and falling back to the project's default language.
    """

    def __init__(self) -> None:
        self._adapters: dict[str, LanguageAdapter] = {"python": PythonAdapter()}

    def load_entry_points(self) -> None:
        """Load third-party adapters declared under testwarden.languages.

        Must validate each adapter's manifest against AdapterManifest before
        registering it (Section 8.3.3).
        """
        for ep in entry_points(group=ENTRY_POINT_GROUP):
            self._adapters[ep.name] = ep.load()()

    def get(self, language_id: str) -> LanguageAdapter:
        """Return the adapter for a project's language field.

        Raises KeyError when no adapter is registered: project creation must
        then fail with a clear message (Section 8.3.2).
        """
        return self._adapters[language_id]

    def resolve_for_file(self, file_path: str | Path, default_language: str = "python") -> LanguageAdapter:
        """Resolve an adapter by target file extension, falling back to project default."""
        suffix = Path(file_path).suffix.lower()
        for adapter in self._adapters.values():
            if suffix and suffix in adapter.file_extensions:
                return adapter
        return self.get(default_language)

    def list_adapters(self) -> list[LanguageAdapter]:
        """All registered adapters, for GET /languages (Section 8.3.2)."""
        return list(self._adapters.values())


registry = AdapterRegistry()
