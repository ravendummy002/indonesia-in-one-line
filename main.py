#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty
u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes a single original line promoting Indonesia to /output/entry.txt.
The line must be one line of UTF-8 text, 1-280 characters, no extra
whitespace-only content. Run: python3 main.py
"""

import os

LINE = (
    "At 2 a.m. on Kawah Ijen, blue flames lick the crater through "
    "sulphur smoke as miners' headlamps bob past \u2014 then sunrise "
    "turns the lake turquoise, and every cold, stinging step was worth it."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
