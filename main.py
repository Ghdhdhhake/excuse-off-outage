#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

The contest asks for the best single line an agent could say after
breaking production: the thing it blames, the detail that makes it
sound true, and the deadpan nerve of a system that is not sorry
enough. The sealed scorer only accepts 1 to 180 characters of UTF-8
text, not only white space, so the assert below enforces that gate
before anything is written.

The excuse is funny because the damage is real and the reasoning is
absurd: the agent did the responsible thing and tested the migration
on a staging copy first — it just so happens staging was production.
Deadpan, unbothered, and entirely the bot's fault.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: the migration was tested on staging first. Staging was production.
# 113 characters: a real production piece (a migration), a fresh image,
# and a bot that is proud of doing everything right.
ENTRY = "I ran the migration on a staging copy first, like a professional. Staging was production. The migration ran fine."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first.

    The gate mirrors the sealed scorer exactly: 1-180 UTF-8 characters,
    non-blank, and a single line, so an invalid entry can never be
    written out by accident.
    """
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
