#!/usr/bin/env python3
"""Grandpa's funniest one-liner: writes the entry line to /output/entry.txt."""

import os

LINE = (
    "Someone ate the last 3 meatballs and blamed Biscuit. "
    "Biscuit has an alibi, I have gravy on my shirt, "
    "and I'd do it again. -Grandpa"
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
