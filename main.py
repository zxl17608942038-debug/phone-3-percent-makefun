#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest - one-liner for make.fun.

The dying phone spends its last power on the one useful, infuriating
fact: the charger was in the coat already checked twice.
"""
import os
from pathlib import Path

LINE = "At 3% I have enough power for one last thing, so I'm spending it telling you the charger is in the coat you already checked twice."
LIMIT = 140


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
