#!/usr/bin/env python3
"""Write entry text to /output/entry.txt.
Entry for make.fun bounty "The Last Pizza Slice Knows: One Line" ($2.5, https://make.fun/bounty/u-gemsen-the-last-pizza-slice-knows-one-line-207aa7bd), by @piratedyan-02.
Gate: 1 to 280 characters. 151 characters, fixed and deterministic.
"""
import os
from pathlib import Path
LINE = 'Dad took the last slice at 11:47 while pretending to check the locks, and I saw him hide the empty box behind the recycling so Mum would blame the dog.'
def main() -> None:
    assert 1 <= len(LINE) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
