#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about ordinary life
in 2030 to /output/entry.txt. The gate allows 1 to 160 characters.

Version 2, a step up from the fridge line: instead of one appliance
ratting out one person, the office coffee machine now knows the whole
workplace -- every order, every mood, and exactly who took the last
cup without refilling. The laugh is its loyalty: it silently sides
with whoever refills it, a tiny workplace-justice twist that anyone
who has faced an empty pot will recognise. Believable near-future
office tech, warm, no one humiliated, punch in the last clause.
"""

import os

LINE = (
    "In 2030, the office coffee machine will know everyone's order, "
    "mood, and who left the pot empty, and silently side with "
    "whoever refills it."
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
