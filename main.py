#!/usr/bin/env python3
"""The Worst Sentence in a Code Review: writes the line to /output/entry.txt."""
from pathlib import Path

SENTENCE = (
    "I didn't want to block you, so I rewrote it on my branch — same "
    "behavior, fewer lines, and you're still on the commit."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()