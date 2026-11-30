"""The agent loop (Sections 6.5, 7.4.2).

Five steps, identical for every language: plan, generate, check, run,
repair. At most three attempts; the import check never consumes an attempt;
after two failed attempts repair routes to a stronger model; an accepted
test is rerun three times in clean containers and any rerun failure marks
it flaky. The agent never edits production code; a test that keeps failing
on an assertion the code contradicts is flagged for human review
(Section 6.5, distinguishing test faults from code bugs).
"""

from app.agent.context import RunContext, TestRecord
from app.config import settings
from app.languages.base import FunctionDef, LanguageAdapter

MAX_ATTEMPTS = settings.max_attempts
IMPORT_RETRY_LIMIT = settings.import_retry_limit


async def run_function(fn: FunctionDef, adapter: LanguageAdapter, ctx: RunContext) -> TestRecord:
    """Run the plan/generate/check/run/repair loop for one function.

    Control flow follows Section 7.4.2: plan from the prompt pack, then up to
    MAX_ATTEMPTS of generate, static_check (with import-fix retries), sandbox
    run, and repair with the failure summary as feedback. Accept only after
    the flaky reruns pass. Owned by stream 6.
    """
    raise NotImplementedError("run_function: implement the loop of Section 7.4.2 (stream 6)")
