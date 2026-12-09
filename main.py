#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to <output>/entry.txt: the git commit message for a
Friday 5 PM production hotfix. The line names what broke (checkout charging
customers twice) and that it is fixed (the 5 PM deploy is reverted), in the
fewest hard words, with the humour drawn from the hour itself: the deploy
that should never have gone out on a Friday at 5 PM.

    fix: revert 5 PM deploy; checkout double-charged

The gate the entry must pass: /output/entry.txt is UTF-8 text of 1 to 100
characters, not only whitespace, exactly one line. This program self-verifies
every run and exits non-zero if the line ever stops passing the gate.

Stdlib only. No network, no randomness, no input files: the same line on
every run, byte for byte.
"""

import os
import sys

# The commit line, composed from its parts so each word earns its place.
SCOPE = "fix"               # conventional-commit scope: it is a fix
ACTION = "revert"           # the fix itself: take the deploy back
HOUR = "5 PM"               # the hour the humour comes from
WHAT_BROKE = "checkout double-charged"  # what broke, in two hard words

# Scoring cues the line is built to hit: fewest hard words first — the
# line must name what broke AND that it is fixed, in one breath. The
# humour comes from the hour itself: a deploy that should never have gone
# out on a Friday at 5 PM, taken back before the weekend starts.
LINE = f"{SCOPE}: {ACTION} {HOUR} deploy; {WHAT_BROKE}"

MIN_CHARS = 1
MAX_CHARS = 100


def build_line() -> str:
    """Compose the commit line from its parts."""
    return LINE


def validate(line: str) -> None:
    """Enforce the competition gate; raise on any violation."""
    if not isinstance(line, str):
        raise ValueError("commit line must be text")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"commit line is {len(line)} chars, gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("commit line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("commit line must be exactly one line")
    if line != line.strip():
        raise ValueError("commit line must not start or end with whitespace")
    # Commit-message shape: the conventional-commit scope ("fix:") says
    # it is a fix, and the ";" pivot separates the revert from what broke.
    if not line.startswith("fix:"):
        raise ValueError("commit line must start with the 'fix:' scope")
    if ";" not in line:
        raise ValueError("commit line must carry the ';' pivot")


def output_path() -> str:
    """Where the grader reads the entry from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = build_line()
    validate(line)
    path = output_path()
    # Write the line exactly: no trailing newline, so the file holds the
    # commit subject and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Verify what landed, by re-reading it.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    if written != line:
        raise ValueError("written entry differs from the built line")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
