#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about ordinary life
in 2030 to /output/entry.txt. The gate allows 1 to 160 characters.

Version 4, wider than the goldfish: two household machines-and-pet
rivals stop fighting and start negotiating. The dog's smart collar
and the robot vacuum both want the same sunny floor; by 2030 they
will settle it like flatmates -- sunny spot for one, crumbs for the
other, and a shared secret about the chewed slipper. Believable
because both devices already exist and already map the home; warm
because the treaty protects everyone; punch in the last clause.
"""

import os

LINE = (
    "In 2030, the dog's smart collar will negotiate with the robot "
    "vacuum: the sunny spot for one, the crumbs for the other, and "
    "the chewed slipper stays secret."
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
