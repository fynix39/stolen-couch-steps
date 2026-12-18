#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

LINE = "Your app stole 8,000 steps I earned shaking my phone on the couch"


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-empty line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
