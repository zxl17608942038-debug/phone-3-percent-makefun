#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest - one-liner for make.fun.

The dying phone spends its last power on the one useful, infuriating
fact: the charger was in the coat already checked twice.

Construction: a last-words setup ("one last thing") promises something
profound; the phone instead spends it on a practical tip that doubles
as an accusation -- you already checked that coat twice. Helpful and
smug at once, which is exactly how a dying phone would go out.
"""
import os
from pathlib import Path

LINE = "At 3% I have enough power for one last thing, so I'm spending it telling you the charger is in the coat you already checked twice."
LIMIT = 140


def validate(line: str) -> str:
    """Guard the contest format: one line, no padding, within limit."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line


def emit() -> str:
    validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
