"""Function parsing: turn a repository into the function table (Section 6.1).

The function table is the common key every later step uses. Parsing itself
lives in the language adapter (adapter.parse); this module walks the tree,
applies the skip rules and writes idempotent functions rows.
"""

from app.ingestion.cloner import ClonedRepo
from app.languages.base import FunctionDef, LanguageAdapter

# Directory names never parsed (Section 6.1, step 3): vendored code, virtual
# environments, build output and existing test directories.
SKIP_DIRS = {
    "vendor",
    "node_modules",
    ".venv",
    "venv",
    "build",
    "dist",
    "target",
    "test",
    "tests",
    "__pycache__",
}


def parse_repository(repo: ClonedRepo, adapter: LanguageAdapter) -> list[FunctionDef]:
    """Parse all source files of the clone through the adapter's grammar.

    Skips SKIP_DIRS, then delegates to adapter.parse (Section 6.1, steps 3-5).
    Owned by stream 2.
    """
    raise NotImplementedError("parse_repository: implement per Section 6.1 (stream 2)")


def write_function_rows(project_id: str, definitions: list[FunctionDef]) -> int:
    """Write FunctionDef rows to the functions table, idempotent per commit.

    Returns the number of rows written (Section 6.1, step 6). Owned by
    stream 2.
    """
    raise NotImplementedError("write_function_rows: implement per Section 6.1 (stream 2)")
