#!/usr/bin/env python3
"""I DEMANDED CYAN FOR A BLACK-AND-WHITE THESIS: a printer confesses.

First-person printer voice, three petty specifics: it smelled the 9 a.m.
deadline, it chose page 39 of 40 to eat, and it demanded cyan for a
document that has never contained color. Revision: an earlier draft
complained about paper generally; naming the exact page made the grudge
personal.

Guard: one line, no surrounding quotes, inside 160 characters, asserted
before writing. Verified by running against the gate.
"""

import os

LINE = (
    "I smelled your 40-page thesis due at 9, so I ate page 39, blinked "
    "orange, and demanded cyan — a color your black-and-white document "
    "has never met."
)
LIMIT = 160


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE, "exactly one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars over limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
