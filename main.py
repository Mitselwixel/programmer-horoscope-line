#!/usr/bin/env python3
"""Programmer Horoscope in One Line — make.fun entry.

Writes exactly one line — a one-line programmer horoscope — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Fully deterministic: no network,
no clock, no randomness. The line is a fixed constant below.
"""

import os
import stat
import sys

LINE = (
    "The stars say your pull request gets approved today "
    "\u2014 by a reviewer who read only the title and felt generous."
)

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    # Gate self-checks, mirroring the sealed scorer: UTF-8 text,
    # one line, 1-159 characters, not only whitespace.
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(f"FAIL: line is {len(LINE)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("FAIL: line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("FAIL: line contains a newline", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("FAIL: line is only whitespace", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(output_path, 0o644)

    # Round-trip verification: read back exactly what was written.
    with open(output_path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    if decoded != LINE:
        print("FAIL: round-trip mismatch", file=sys.stderr)
        return 1
    if raw.endswith(b"\n"):
        print("FAIL: trailing newline written", file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(output_path).st_mode)
    if mode != 0o644:
        print(f"FAIL: mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1

    print(f"Wrote {output_path}: {len(LINE)} chars, 1 line, no trailing newline")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
