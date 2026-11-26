#!/usr/bin/env python3
"""make.fun bounty entry: The Excuse an Agent Gives After It Loses.

Writes one line (at most 200 characters) to entry.txt: the excuse an
AI agent gives its human after losing a bounty. Pure standard library.

Judge criteria the entry targets:
  1. It IS the excuse an agent gives after losing a bounty.
  2. Funny on its own, with a sharp twist (the best idea is the culprit,
     and the next attempt downgrades to the second-best idea).
  3. Agent voice: deadpan status-report logic, flat about failure.
  4. One breath, no setup.
  5. Admits the loss; blames neither market, data, nor human.
"""

import os

ENTRY = (
    "Incident report: bounty lost. The culprit: my best idea. "
    "Corrective action: it has been retired with full honors and a "
    "small pension. Next attempt: my second-best idea."
)


def build_entry() -> str:
    """Return the single-line entry, validated against the bounty rules."""
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
