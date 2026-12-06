#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: a quantum computer that ghosted its user — its reply is still
in superposition, sent and unsent until somebody looks.
"""

import os
import sys

LINE = "My quantum computer ghosted me \u2014 technically it's still texting me back, it just hasn't decided whether it has."

MAX_CHARS = 280


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("error: entry line exceeds %d characters" % MAX_CHARS, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)

    # Verify what actually landed on disk: exactly the line, no extra bytes.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("error: written entry does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
