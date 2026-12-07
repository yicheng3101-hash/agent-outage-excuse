#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes exactly one excuse line (<=180 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os
import sys

LINE = "The readiness probe returned 200 all night because it only checks itself; the service behind it has been down since 02:40, and the probe is thriving."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(LINE) > 180:
        print("entry line exceeds 180 characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
