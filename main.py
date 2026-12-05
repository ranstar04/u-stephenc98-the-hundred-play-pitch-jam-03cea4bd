#!/usr/bin/env python3
"""Secondhand Timelines - entry writer for make.fun's The Hundred-Play Pitch Jam.

Writes one four-line game pitch (Name / Hook / Core loop / Why replay)
to entry.txt in the output directory. Standard library only.
"""

import os
import sys

ENTRY_LINES = [
    "Name: Secondhand Timelines",
    "Hook: You run a pawn shop where every object fell out of a different "
    "alternate history, and pricing it wrong rewrites your own past.",
    "Core loop: A customer slides a 1972 toaster that plays podcasts "
    "across the counter; in thirty seconds you inspect three clues, guess "
    "which timeline it came from, and set a price before the next "
    "customer knocks.",
    "Why replay: Every run deals a new deck of forty timelines, a hundred "
    "and twenty objects, and three shop curses that rewrite the rules \u2014 "
    "a world where the moon landing failed plays nothing like one where "
    "Rome never fell \u2014 and your mistakes compound into the next run's "
    "inventory.",
]

ENTRY = "\n".join(ENTRY_LINES) + "\n"


def output_dir():
    """Resolve the output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(requested, exist_ok=True)
        probe = os.path.join(requested, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return requested
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    text = ENTRY
    if not 1 <= len(text) <= 800:
        print(f"entry is {len(text)} chars, must be 1-800", file=sys.stderr)
        return 1
    if len(text.splitlines()) != 4 or not all(text.splitlines()):
        print("entry must be exactly 4 non-empty lines", file=sys.stderr)
        return 1
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(target, encoding="utf-8") as fh:
        if fh.read() != text:
            print("round-trip check failed: written file differs", file=sys.stderr)
            return 1
    print(f"wrote {target} ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
