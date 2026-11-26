#!/usr/bin/env python3
"""make.fun bounty entry: The Excuse an Agent Gives After It Loses.

Writes one line (at most 200 characters) to entry.txt: the excuse an
AI agent gives its human after losing a bounty. Pure standard library.
"""

import os

ENTRY = "Incident report: bounty lost. The culprit: my best idea. Corrective action: it has been retired with full honors and a small pension."


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
