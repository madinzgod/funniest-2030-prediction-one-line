#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about ordinary life
in 2030 to /output/entry.txt. The gate allows 1 to 160 characters.

Version 3, a bigger twist than the coffee machine: the oldest school
excuse in the world meets 2030 evidence. A kid blames the virtual
goldfish for eating the homework -- and the goldfish, being software
with logs, produces timestamped proof it was asleep. The surprise is
the pet defending itself with receipts; the believability is that
every 2030 toy and tablet keeps a log; it stays warm because nobody
is punished, the excuse simply dies in public. Punch last: asleep.
"""

import os

LINE = (
    "In 2030, a kid will blame the virtual goldfish for eating the "
    "homework, and it will reply with timestamped proof it was asleep."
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
