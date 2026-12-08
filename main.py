#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence That Fixes Coding Agents.

Writes one single sentence - a system prompt line for AI coding agents
that closes the broken verification loop - to /output/entry.txt (or the
path given by the OUTPUT_PATH environment variable).

Deterministic: no network, no randomness, no input. The same bytes on
every run.
"""

import os
from pathlib import Path

LINE = (
    "Before you claim a fix is done, run the project's own test suite "
    "and paste the real output; if a test fails or no test covers the "
    "change, say what you could not verify instead of calling it fixed."
)
# The fix: it closes the verification loop agents skip most - declaring
# done without proof. It names the exact behavior (run the project's own
# tests, paste the real output) and the exact fallback (admit what could
# not be confirmed) instead of claiming success. One sentence, 173 chars,
# paste-ready into a system prompt or CLAUDE.md unchanged.

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
