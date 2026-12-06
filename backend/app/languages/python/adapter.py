"""PythonAdapter: the built-in adapter for Python repositories (Section 8.3).

Toolchain (Section 5.4): tree-sitter-python for parsing, pytest as the test
framework, coverage.py with branch measurement for coverage, mutmut for
mutation testing, and an ast-based import check for static_check.

Every method is a skeleton: it documents what it must do and raises
NotImplementedError. Owning streams are listed per method (Section 7.3).
"""

from pathlib import Path

from app.languages.base import (
    AdapterManifest,
    EnvSpec,
    FileCoverage,
    FunctionDef,
    Issue,
    MutationSummary,
    PromptPack,
)
from app.sandbox.results import RunResult

MANIFEST = AdapterManifest(
    id="python",
    display_name="Python",
    extensions=[".py"],
    build_files=["pyproject.toml", "requirements.txt"],
    sandbox_image="tw-sandbox-python:3.11",
    test_framework="pytest",
    coverage_tool="coverage.py",
    mutation_tool="mutmut",
    min_core_version="1.0",
)


class PythonAdapter:
    """Language adapter for Python (this term's only target)."""

    id = "python"
    file_extensions = (".py",)
    sandbox_image = "tw-sandbox-python:3.11"
    manifest = MANIFEST

    def detect_env(self, repo: Path) -> EnvSpec | None:
        """Look for pyproject.toml, then requirements.txt (Section 6.1, step 2).

        Return an EnvSpec describing the build setup, or None when neither
        exists and the project must be reported as incompatible. Owned by
        stream 2.
        """
        raise NotImplementedError("detect_env: implement per Section 6.1 (stream 2)")

    def install_command(self, env: EnvSpec) -> list[str]:
        """Build the dependency-install command for the sandbox image (Section 6.1).

        A failed install gets one LLM-assisted retry that proposes a fixed
        command (Section 6.1, environment setup). Owned by stream 2.
        """
        raise NotImplementedError("install_command: implement per Section 6.1 (stream 2)")

    def parse(self, repo: Path) -> list[FunctionDef]:
        """Parse every .py file with tree-sitter-python into FunctionDef rows.

        Skip vendored directories, virtual environments, build output and
        existing test directories (Section 6.1, steps 3-5). Compute the
        qualified name, line range, body_start_line and complexity (branch
        count plus one). Owned by stream 2.
        """
        raise NotImplementedError("parse: implement per Section 6.1 (stream 2)")

    def test_command(self, test_file: Path) -> list[str]:
        """Return the pytest command that runs one generated test file."""
        raise NotImplementedError("test_command: implement per Section 6.5 (stream 5)")

    def coverage_command(self) -> list[str]:
        """Return the coverage.py command with branch measurement (Section 6.4.3)."""
        raise NotImplementedError("coverage_command: implement per Section 6.4.3 (stream 4)")

    def parse_coverage(self, raw: Path) -> list[FileCoverage]:
        """Convert the coverage.py report into neutral FileCoverage rows.

        The coverage join in app.coverage applies the four-state rule of
        Section 6.4.1 to these line sets. Owned by stream 4.
        """
        raise NotImplementedError("parse_coverage: implement per Section 6.4.3 (stream 4)")

    def mutation_command(self, targets: list[FunctionDef]) -> list[str]:
        """Return the mutmut command bounded to the given functions (Section 6.7)."""
        raise NotImplementedError("mutation_command: implement per Section 6.7 (stream 4)")

    def parse_mutation(self, raw: Path) -> MutationSummary:
        """Parse mutmut results into a MutationSummary (Section 6.7).

        Timed-out mutants count as killed, as the tool itself does, and the
        timeout count is kept for transparency. Owned by stream 4.
        """
        raise NotImplementedError("parse_mutation: implement per Section 6.7 (stream 4)")

    def parse_run(self, raw: Path) -> RunResult:
        """Parse pytest's JUnit XML report into a normalised RunResult (Section 6.6)."""
        raise NotImplementedError("parse_run: implement per Section 6.6 (stream 5)")

    def prompt_pack(self) -> PromptPack:
        """Return the pytest prompt pack: plan, generate and repair templates.

        Prompts state the hard rules of Section 6.5: no network, no real
        time, no unseeded randomness, no file writes outside a temporary
        directory, deterministic assertions only. Repository text goes into
        the delimited, untrusted data section (Section 6.5.1). Owned by
        stream 6.
        """
        raise NotImplementedError("prompt_pack: implement per Section 6.5.1 (stream 6)")

    def static_check(self, test_source: str, repo: Path) -> list[Issue]:
        """Verify syntax, imports, and referenced symbols against ast + built venv.

        Failures feed back to the model as a repair prompt and ARE charged to
        the bounded per-target attempt budget (preventing infinite retry loops).
        Owned by stream 6.
        """
        raise NotImplementedError("static_check: implement per Section 6.5 (stream 6)")
