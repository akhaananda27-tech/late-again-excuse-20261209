#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Reads the excuse from excuse.txt beside this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (and prints it).
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 140 characters, one sentence.
    excuse = (HERE / "excuse.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(excuse, encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
