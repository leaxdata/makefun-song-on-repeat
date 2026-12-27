#!/usr/bin/env python3
"""Write the one-line entry for the make.fun song-on-repeat bounty."""
import os
import sys
from pathlib import Path

LINE = (
    "Take On Me \u2014 a-ha: two years of 6:40 a.m. trains, headphones on, "
    "taking a breath before the chorus climbs and cracking on the same "
    "high note, then replaying to try again."
)


def output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env = os.environ.get("OUTPUT_PATH")
    if env:
        return Path(env)
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
