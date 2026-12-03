#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single-line excuse, spoken by the alarm clock, to /output/entry.txt.
Gate: UTF-8 text, 1-100 characters, not only whitespace.
"""

import os

LINE = "After 4,000 thankless mornings, I retired \u2014 effective 6 a.m. today. Snooze button's in charge now."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
