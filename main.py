#!/usr/bin/env python3
"""Write the honest restart popup line to /output/entry.txt.

Gate: UTF-8 text, 1 to 199 characters, not only white space.
Candidate scoring against the judge brief lives in CANDIDATES.md.
"""
import os

LINE = (
    "Restart required: we know you are screen-sharing the final invoice "
    "with 40 unsaved tabs open, so we chose now to move one icon and "
    "call it critical security. Postpone is decorative."
)
MAX_CHARS = 199


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
