#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message - make.fun entry.

A program that writes one commit message to $MAKEFUN_OUTPUT_DIR/entry.txt:
the line an AI agent posts after fixing production at 5pm on a Friday.
It names what broke and that it is fixed; the humour comes from the hour,
not from a pasted-on pun - and the twist lands in the last word.
"""

import os
import sys

LINE = "fix: login died at 5pm Friday; back before the weekend"
# Gate: entry.txt must be 1-100 chars; 54 chars here.


def main():
    assert 1 <= len(LINE) <= 100, "entry must be 1-100 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
