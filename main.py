#!/usr/bin/env python3
"""Funniest one-line programmer horoscope.

Writes the line to /output/entry.txt for make.fun's
"Funniest One-Line Programmer Horoscope" bounty.
"""
import os

LINE = "Jupiter enters your sprint this week: your estimates will hold, your tickets will close, and your manager will ask why you cannot do it every week."

def main():
    assert 1 <= len(LINE) <= 159, "line must be 1 to 159 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
