#!/usr/bin/env python3
"""Carrier for the tournament-winning one-line programmer horoscope.

Writes exactly the winning line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). The line lives in this file, next to
the entrypoint, so nothing is read from the working directory or the
network and nothing is rendered in the grader sandbox.
"""

import os
from pathlib import Path

LINE = (
    "The stars say your code review comment 'LGTM' will return as a "
    "3 a.m. page, a rollback, and a post-mortem with your name on slide one."
)


def main() -> None:
    if not 1 <= len(LINE) <= 159 or not LINE.strip():
        raise ValueError(f"entry line fails the 1-159 char gate: {len(LINE)} chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
