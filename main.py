#!/usr/bin/env python3
"""Write the one-line entry for the make.fun worst-advice bounty."""

import os
from pathlib import Path

LINE = (
    "'Just hit it until it works' fixed my TV, killed my laptop, and got me "
    "escorted out of the Apple Store by an actual Genius."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")

    written = output.read_text(encoding="utf-8")
    lines = written.splitlines()
    assert len(lines) == 1, "entry must be a single line"
    assert lines[0] == LINE, "entry changed on write"
    assert 1 <= len(lines[0]) <= 130, "entry must be 1-130 characters"
    print(f"{lines[0]} ({len(lines[0])} chars)")


if __name__ == "__main__":
    main()
