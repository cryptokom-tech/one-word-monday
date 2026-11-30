"""One Word Monday — entry program.

Writes exactly one word to /output/entry.txt: "Jetlag" (6 bytes,
no trailing newline, so the judge sees the word and nothing else).
Monday is social jetlag: the body clock still lives on weekend
time while the week has already started.
"""

import os
import sys

WORD = "Jetlag"


def main() -> int:
    if not (1 <= len(WORD) <= 16) or any(c.isspace() for c in WORD):
        print("entry must be one word of 1-16 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)
    with open(path, "r", encoding="utf-8") as fh:
        if fh.read() != WORD:
            print("read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
