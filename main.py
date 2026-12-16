#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about ordinary life
in 2030 to /output/entry.txt. The gate allows 1 to 160 characters.

Version 6, the widest and warmest: every family already lives in a
group chat with hundreds of unread messages, so a 2030 AI summariser
inside it is the most believable forecast here. The wit is the
compression -- 400 messages become three lines every family on earth
recognises: mother says eat, father sent a blurry photo, dinner is
Sunday. Specific, gentle, no butt of the joke, punch in the list.
"""

import os

LINE = (
    "In 2030, every family group chat will have an AI that "
    "summarises 400 messages as: 'Mom says eat, Dad sent a blurry "
    "photo, dinner is Sunday.'"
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
