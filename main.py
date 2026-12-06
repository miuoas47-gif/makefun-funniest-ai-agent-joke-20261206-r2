#!/usr/bin/env python3
"""Write one line -- the funniest AI agent joke -- to entry.txt.

Entrypoint for make.fun's "One-Liner Open: The Funniest AI Agent Joke"
bounty. Runs with no arguments, exits 0, and writes exactly one line of
text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no network, no randomness: fully deterministic.
"""

import os

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

JOKE = (
    "I asked my AI agent for a day off, and it scheduled a meeting to "
    "discuss my workload -- then delegated the meeting to another agent."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
