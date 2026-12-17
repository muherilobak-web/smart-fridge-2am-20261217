#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group chat message to entry.txt.

The bounty gate allows one sentence of at most 180 characters. The text is
kept in three named beats below so the setup, the fridge's observation, and
the closing comparison stay easy to audit without changing the final bytes.
"""

import os
from pathlib import Path

MAX_ENTRY_CHARS = 180

OPENING = "Family group chat, it's your smart fridge at 2 AM: fourth door opening,"
OBSERVATION = "and Dad's in my cold light eating handfuls of shredded cheese like a"
PUNCHLINE = "raccoon with a mortgage."

ENTRY = " ".join((OPENING, OBSERVATION, PUNCHLINE))


def validate_entry(text: str) -> None:
    """Fail before writing if the entry would break the bounty gate."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters; limit is {MAX_ENTRY_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line with no newline")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry text must be exactly one sentence")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # write_text adds no trailing newline; chmod keeps the file readable
    # by the grader regardless of the process umask.
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
