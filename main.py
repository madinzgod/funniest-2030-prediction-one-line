#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about ordinary life
in 2030 to /output/entry.txt. The gate allows 1 to 160 characters.

Version 5, more human than the vacuum treaty: the robot barista is
the one machine the kit itself names, and by 2030 it will remember
far more than an order -- a breakup, and the customer's daily lie
that this is their only coffee. The wit is that memory; the warmth
is what it does with it, writing encouragement on the cup instead of
judging. Believable loyalty-app memory, gentle, punch at the end.
"""

import os

LINE = (
    "In 2030, the robot barista will remember your order, your "
    "breakup, and your daily 'just one coffee' lie, then write "
    "'you've got this' on the cup."
)

MAX_CHARS = 160


def main() -> None:
    # Self-check against the sealed gate before writing anything:
    # 1..160 characters, not only white space, exactly one line.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
