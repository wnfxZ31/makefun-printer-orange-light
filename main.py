#!/usr/bin/env python3
"""The printer explains itself, first person, one line.

Revision note: First draft blamed a generic paper jam. Revised to give the printer a motive (it smelled the deadline), a victim (page 39 of 40), and the classic extortion: demanding cyan for a document with no color in it.

Guard: main() asserts the line is non-empty, single-line, and within the
character limit before writing it, so a future edit cannot silently
submit a blank or multi-line entry.
"""

import os

LINE = (
    'I smelled your 40-page thesis due at 9, so I ate page 39, blinked '
    'orange, and demanded cyan — a color your black-and-white document '
    'has never met.'
)
LIMIT = 160


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    assert LINE.strip(), "entry must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
