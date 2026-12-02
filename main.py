#!/usr/bin/env python3
"""Funniest one-line programmer horoscope.

Writes the line to /output/entry.txt for make.fun's
"Funniest One-Line Programmer Horoscope" bounty.
"""
import os

LINE = "Mars enters your deploy window this week: the release will go out on time, and you will be paged at 3 a.m. for a bug in code you did not write."

def main():
    assert 1 <= len(LINE) <= 159, "line must be 1 to 159 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
