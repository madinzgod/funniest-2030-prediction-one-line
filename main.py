#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about ordinary life
in 2030 to /output/entry.txt. The gate allows 1 to 160 characters.

Version 7, a new domain with a sharper twist than the family-chat
summariser: smart doorbells already recognise faces and parcels, so
by 2030 one that knows the household's social weather is believable.
The wit is the three-way split -- rider greeted by name, dog stood
down, owner warned -- and the punch is the most feared visitor in
suburbia: the neighbour arriving with homegrown zucchini. Gentle,
specific, nobody is the butt except a vegetable nobody asked for.
"""

import os

LINE = (
    "In 2030, your doorbell will greet the delivery rider by name, "
    "tell the dog 'not for you,' and whisper to you: 'Quick, hide "
    "-- neighbour, more zucchini.'"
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
