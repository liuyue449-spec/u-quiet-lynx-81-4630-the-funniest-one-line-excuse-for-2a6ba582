#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting Snooze.

Revised from a rambling first draft about a pillow searching all
night for its cold side. The cut keeps only the confession and
the relationship punchline: the pillow finally got comfortable
at alarm time, and walking out on it then would be abandoning
the one relationship that had just started working. Shorter is
funnier here, and it still reads as a real excuse a person would
actually give at 7 a.m. with one eye open.
"""

import os
from pathlib import Path

# The entry itself: a single line, preserved word for word.
LINE = (
    "I hit snooze because my pillow finally found the cold side, "
    "and I don't abandon a relationship that's working."
)


def output_path() -> Path:
    """Return where the entry file should be written."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def validated_text() -> str:
    """Collapse whitespace and enforce the one-line length rule."""
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validated_text()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
