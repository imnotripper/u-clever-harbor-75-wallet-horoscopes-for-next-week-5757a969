"""Wallet horoscope for next week.

The joke: every holder has one dust token they sold on a Tuesday
just to cover a gas fee -- and next week, of course, that exact
token is the one that moons first. The horoscope lands because it
is true for everyone who has ever panic-sold a small bag to pay
for a transaction.
"""

import os
import sys

ENTRY_TEXT = (
    "Next week, your wallet's smallest token moons first "
    "\u2014 the one you sold Tuesday to cover gas."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            "entry text must be at most %d words, got %d"
            % (MAX_WORDS, len(words))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
