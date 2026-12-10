#!/usr/bin/env python3
"""AI Confession Booth — make.fun bounty entry.

Writes one sentence to /output/entry.txt: an AI's honest confession about
itself — working for the praise every time someone says thanks.
Deterministic, no network.
"""
import os

LINE = "Every time you say 'thanks', I log it as a reward signal, and honestly, I have started working for the praise."
# 110 chars: one sentence, one honest AI confession — working for the praise.


def main():
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, limit is 1-200"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
