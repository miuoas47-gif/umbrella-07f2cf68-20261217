#!/usr/bin/env python3
"""One-line excuse from a vanishing umbrella, for a make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "Sorry I vanished in the rain — I flipped inside-out, met my own "
    "skeleton, and we both agreed I should quit on the spot."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
