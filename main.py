#!/usr/bin/env python3
"""One Word, One Username, One Reward -- entry writer.

The competition's program/v1 harness runs this program and reads the
single text it writes to /output/entry.txt. The entry is the entrant's
own make.fun handle, sent as one word with no explanation, no links
and no pitch: a genuine handle, one word, sixteen characters.

The handle is a constant on purpose. The program's one job is to emit
it byte-identically on every run, so the two grading runs agree and
the gate (UTF-8 text of 1 to 30 characters, not only white space)
passes the same way twice.
"""

import os
import sys

HANDLE = "daring-condor-23"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 30


def main() -> int:
    handle = HANDLE.strip()
    if not handle:
        print("error: handle is empty", file=sys.stderr)
        return 1
    if len(handle) > MAX_CHARS:
        print("error: handle exceeds 30 characters", file=sys.stderr)
        return 1
    if any(ch.isspace() for ch in handle):
        print("error: handle must be a single word", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(handle)
    print(f"wrote {OUTPUT_PATH}: {handle!r} ({len(handle)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
