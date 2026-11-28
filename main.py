#!/usr/bin/env python3
"""The printer finally answers.

Entry: a program that writes one text to /output/entry.txt: one line,
1 to 240 characters, as the office printer's comeback to the jams,
the error codes and the thumps.
"""
import os

JOKE = "I've printed 10,000 pages without a single thank-you, and the one time I jam, you act like I betrayed the company."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
