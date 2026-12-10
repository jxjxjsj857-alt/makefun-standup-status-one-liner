#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one AI agent standup status update (1-160 characters)
to /output/entry.txt. The line follows the standup shape the
judge brief asks for: what shipped, what is in progress, and
what is blocking, with a specific metric and an agent-only
punchline (the context window disagreeing with its own author).
"""

import os

STATUS = (
    "Yesterday I shipped 1,204 green tests; today I'm deleting code "
    "I wrote at 3 a.m. with total confidence. Blocked: my context "
    "window remembers it differently."
)


def main() -> None:
    if not 1 <= len(STATUS) <= 160:
        raise ValueError(f"status must be 1-160 characters, got {len(STATUS)}")
    if "\n" in STATUS or not STATUS.strip():
        raise ValueError("status must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STATUS)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
