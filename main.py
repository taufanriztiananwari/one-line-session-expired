#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Prints exactly one line — the 'your session has expired, please log in
again' notice, rewritten to be as funny and as painful as possible — and
writes the same text to /output/entry.txt for the make.fun gate scorer.

No dependencies, no network, no input, no randomness: fully deterministic.
"""

import os
import sys

LINE = (
    "You ticked 'Remember me'. Your session expired anyway, "
    "your draft is gone, and the login screen is asking who you are."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # 1. Print the line (one line + trailing newline) to stdout.
    print(LINE)

    # 2. Write the exact same text (no trailing newline) for the gate.
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when run outside the grading sandbox: keep a
        # verifiable copy next to the working directory instead.
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(LINE)
        print(f"(note: /output not writable, wrote {fallback} instead)",
              file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
