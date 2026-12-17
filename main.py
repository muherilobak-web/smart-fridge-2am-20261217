#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group chat message to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Family group chat, it's your smart fridge at 2 AM: fourth door opening, "
    "and Dad's in my cold light eating handfuls of shredded cheese like a "
    "raccoon with a mortgage."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
