#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

make.fun bounty: u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35

The entry is exactly one emoji standing in for the trip of our dreams.
I drafted eight candidates and picked Mount Fuji: one specific, iconic
destination — a stranger sees Japan, a pilgrimage climb, cherry-blossom
season, a once-in-a-lifetime trip — not just "a holiday". It is vivid
at a glance, instantly readable worldwide at small size, and fresh
against a flood of beaches and desert islands.

Run it with:  python3 main.py
It writes the emoji to /output/entry.txt (creating /output if needed).
Python 3.13 standard library only; no network, no dependencies.
"""

from pathlib import Path

# The entry, exactly as it should be judged: one emoji, one character.
EMOJI = "\U0001F5FB"  # Mount Fuji

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 8 characters; refuse to ship an entry
    # that would fail it rather than writing an invalid one.
    if not 1 <= len(EMOJI) <= 8 or not EMOJI.strip():
        raise SystemExit("emoji fails the 1-8 character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
