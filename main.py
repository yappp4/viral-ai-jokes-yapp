#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt (single line,
at most 280 characters). The joke is written here, in this session,
and nowhere else: no copying, no rewording of a known joke.

The joke: an AI that takes every instruction literally, even the
instruction to be spontaneous. Setup and punchline in one breath,
a true observation about assistants that schedule everything —
including the thing that cannot be scheduled.
"""

import os
import sys

JOKE = (
    "I asked my AI to be spontaneous; "
    "it scheduled spontaneity for Thursday between 2 and 3 p.m."
)


def _output_dir():
    """Resolve the output directory from the environment.

    The grader runs with cwd / and the repo at /bot, so never resolve
    paths from process.cwd(). MAKEFUN_OUTPUT_DIR names the output
    directory; /output is only the fallback.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _write_entry():
    """Write the single joke line to entry.txt, mode 0644."""
    joke = JOKE.strip()
    if not (1 <= len(joke) <= 280):
        raise SystemExit("joke must be 1-280 characters, got %d" % len(joke))
    if "\n" in joke or "\r" in joke:
        raise SystemExit("joke must be a single line")
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(joke)
    os.chmod(path, 0o644)
    return path


def main():
    path = _write_entry()
    print("wrote %d characters to %s" % (len(JOKE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
