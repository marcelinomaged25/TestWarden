"""The LanguageAdapter interface and its neutral data types (Sections 7.4.1, 8.3).

The language-neutral core (orchestrator, agent loop, ranking, result store)
talks only to this interface. Adapters are discovered through the registry
(Section 8.3.2) and selected by the project's language field.

These dataclasses, together with the SQLAlchemy models in app.db, are the
typed contracts between the eight work streams (Section 7.3).
"""

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Protocol, runtime_checkable

if TYPE_CHECKING:
    from app.sandbox.results import RunResult


@dataclass
class AdapterManifest:
    """The manifest every adapter ships and the registry validates (Section 8.3.3)."""

    id: str
    display_name: str
    extensions: list[str]
    build_files: list[str]
    sandbox_image: str
    test_framework: str
    coverage_tool: str
    mutation_tool: str
    min_core_version: str = "1.0"


@dataclass
class EnvSpec:
    """Detected build setup of a repository (Section 6.1, step 2).

    kind names the build system ("pyproject", "requirements", "maven",
    "gradle", ...); details carries tool-specific values such as the JDK
    release. detect_env returns None when the repository is incompatible.
    """

    kind: str
    details: dict = field(default_factory=dict)


@dataclass
class FunctionDef:
    """One parsed function or method (Section 6.1, step 5).

    Mirrors a row of the functions table; body_start_line is the first line
    after the signature and decorators and is what the coverage rule uses
    (Section 6.4).
    """

    file: str  # path relative to the repository root
    name: str  # qualified name, e.g. Order.apply_coupon
    start_line: int
    end_line: int
    body_start_line: int
    complexity: int  # branching nodes plus one


@dataclass
class FileCoverage:
    """Adapter-neutral coverage for one file (Section 6.4.3).

    Line numbers refer to the source file. missing_branches maps a line to
    its number of missed branches; the coverage join (Section 6.4.1) turns
    these sets into the four-state status.
    """

    file: str
    executable_lines: set[int]
    executed_lines: set[int]
    missing_branches: dict[int, int] = field(default_factory=dict)


@dataclass
class MutationSummary:
    """Adapter-neutral mutation result for one target (Section 6.7)."""

    total: int
    killed: int
    timeouts: int = 0  # timed-out mutants count as killed and are reported


@dataclass
class Failure:
    """One test failure: name, message and a stack excerpt (Section 6.6)."""

    name: str
    message: str
    stack: str = ""


@dataclass
class Issue:
    """One problem found by static_check, fed back as a repair prompt (Section 6.5)."""

    message: str
    line: int | None = None


@dataclass
class PromptPack:
    """Prompt templates and assertion style for one language (Sections 6.5.1, 8.3).

    plan(fn, gap) builds the plan prompt; generate and repair follow the same
    trusted/untrusted section structure of Section 6.5.1, where repository
    text is wrapped in delimiters and treated as data, never instructions.
    """

    plan: Callable[..., str]
    generate: Callable[..., str]
    repair: Callable[..., str]
    style_notes: str = ""


@runtime_checkable
class LanguageAdapter(Protocol):
    """The eleven adapter operations of Section 7.4.1, grouped in Section 8.3.1."""

    id: str  # "python", "java", "typescript"
    file_extensions: tuple[str, ...]
    sandbox_image: str

    # Discover
    def detect_env(self, repo: Path) -> EnvSpec | None: ...
    def install_command(self, env: EnvSpec) -> list[str]: ...

    # Understand
    def parse(self, repo: Path) -> list[FunctionDef]: ...

    # Execute
    def test_command(self, test_file: Path) -> list[str]: ...
    def coverage_command(self) -> list[str]: ...
    def parse_coverage(self, raw: Path) -> list[FileCoverage]: ...
    def mutation_command(self, targets: list[FunctionDef]) -> list[str]: ...
    def parse_mutation(self, raw: Path) -> MutationSummary: ...
    def parse_run(self, raw: Path) -> "RunResult": ...

    # Generate
    def prompt_pack(self) -> PromptPack: ...
    def static_check(self, test_source: str, repo: Path) -> list[Issue]: ...
