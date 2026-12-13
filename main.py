# SPDX-License-Identifier: MIT
"""One-line Yelp review by a game character rating its player.

The competition gate accepts UTF-8 text of 1 to 199 characters that is
not only white space, written to /output/entry.txt. This program holds
the single review line, validates it against that gate, writes it out,
and prints it.
"""

import os
import sys

MAX_CHARS = 199

# The Chosen One has opinions about potion hoarding. One star, because
# zero stars is not an option on Yelp and he checked.
REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Chosen One here: my player let me die "
    "clutching 99 healing potions saved \"for later,\" reloaded, bought "
    "20 more, and called it strategy. Later never came."
)


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    # Must round-trip as UTF-8, as the gate reads it that way.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to /tmp/entry.txt locally."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "/tmp/entry.txt"


def main() -> int:
    line = validate(REVIEW)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print(f"({len(line)} characters, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
