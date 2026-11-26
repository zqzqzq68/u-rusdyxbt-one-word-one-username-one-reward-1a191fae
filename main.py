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


def verify_entry() -> str:
    """Read the entry back and check it against the gate.

    The gate needs UTF-8 text of 1 to 30 characters, not only white
    space, and the judge needs a single word. Reading the file back
    proves the bytes on disk are the handle, not just what was handed
    to the writer.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    if not text or text != text.strip() or len(text) > MAX_CHARS:
        print(f"error: entry on disk fails the gate: {text!r}",
              file=sys.stderr)
        raise SystemExit(1)
    if any(ch.isspace() for ch in text):
        print(f"error: entry on disk is not a single word: {text!r}",
              file=sys.stderr)
        raise SystemExit(1)
    return text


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
    verified = verify_entry()
    print(f"wrote {OUTPUT_PATH}: {verified!r} "
          f"({len(verified)} characters, verified on disk)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
