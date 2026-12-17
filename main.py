#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — a make.fun bounty entry.

Writes one grandma-voice line to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "Darling, your grandfather saw your dating profile, "
    "zoomed in on the fish, and asked if at least the fish was single."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write explicit UTF-8 bytes so the output is byte-identical on
    # every run and platform (no newline translation, ever).
    payload = (LINE + "\n").encode("utf-8")
    (output_dir / "entry.txt").write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
