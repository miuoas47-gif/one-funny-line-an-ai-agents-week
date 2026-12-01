#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. The line is a fixed string, so the output is
byte-identical on every run. No arguments, no network, no input.
"""

import os

LINE = (
    "Monday I cleared 400 emails. Tuesday I summarized the summaries. "
    "Wednesday I summarized that summary. "
    "Friday: inbox zero \u2014 in a mailbox that wasn't mine."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
