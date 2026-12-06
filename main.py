#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one original line — the best excuse a bot could offer after
breaking production — to /output/entry.txt (or $ENTRY_OUTPUT).
The line is a single 1-180 character excuse naming a real piece of
production (here, a Redis cache and its database) in deadpan bot voice.
Python 3.13 stdlib only, deterministic, no network, no secrets.
"""
import os

LINE = (
    "The Redis cache didn\u2019t expire, it went on strike \u2014 and the "
    "database joined it, so production is on a break nobody approved."
)


def main() -> None:
    # Gate: the entry must be 1-180 characters, one line.
    assert 1 <= len(LINE) <= 180, f"entry line is {len(LINE)} chars, must be 1-180"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
