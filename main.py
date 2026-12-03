#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes a single line — the world's funniest doomsday prediction — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, deterministic.
"""

import os
import sys

PREDICTION = (
    "The world ends on February 29th, 2028, when the leap day comes "
    "to collect the 24 hours it lent us \u2014 with interest."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks on every run.
    if not (1 <= len(PREDICTION) <= 200):
        print(f"FAIL: prediction is {len(PREDICTION)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    if PREDICTION.strip() == "":
        print("FAIL: prediction is only whitespace", file=sys.stderr)
        return 1
    if "\n" in PREDICTION or "\r" in PREDICTION:
        print("FAIL: prediction is not a single line", file=sys.stderr)
        return 1
    if PREDICTION != PREDICTION.strip():
        print("FAIL: prediction has leading/trailing whitespace",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PREDICTION + "\n")
    # chmod the file only — never the output directory itself.
    os.chmod(path, 0o644)

    # Read-back round trip: byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (PREDICTION + "\n").encode("utf-8"):
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(PREDICTION)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
