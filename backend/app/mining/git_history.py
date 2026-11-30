"""Git history mining with GitPython (Section 6.2).

Algorithm: iterate commits on the default branch; mark a commit as a fix
when its message matches fix / bug / error (case-insensitive, word
boundaries); take the diff against the first parent and collect changed
line ranges in the old file; translate old line numbers to current ones
with git blame line tracking; look up the current function table; increment
fix_commit_count and keep the latest fix date in last_fix_at.

Known limits (reported as threats to validity, Chapter 10): commit messages
can mislabel fixes, squashed merges hide history, renamed functions lose
their history.
"""

import re

FIX_MESSAGE = re.compile(r"\b(fix|bug|error)\b", re.IGNORECASE)


def is_fix_commit(message: str) -> bool:
    """The fix-commit filter of Section 6.2, step 2."""
    return bool(FIX_MESSAGE.search(message))


def mine_risk_profiles(repo_path: str, project_id: str) -> int:
    """Mine one cloned repository and write risk_profiles rows.

    Returns the number of functions linked to at least one fix commit.
    Line-range linking follows Section 6.2, steps 3-5. Owned by stream 3.
    """
    raise NotImplementedError("mine_risk_profiles: implement per Section 6.2 (stream 3)")


def build_priority_queue(project_id: str) -> list[str]:
    """Build the ordered function queue the agent loop works through (Section 6.3).

    priority = risk_norm * coverage_gap; ties broken by complexity; unknown
    functions are scheduled after a coverage measurement of their file.
    After a run, functions whose accepted tests killed less than half of
    their mutants get coverage_gap raised to 0.5. Owned by stream 3.
    """
    raise NotImplementedError("build_priority_queue: implement per Section 6.3 (stream 3)")
