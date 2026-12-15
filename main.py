#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins entry: one line, no padding.

Revision pass: the excuse is validated before it is written, so the
shipped entry stays one clean line inside the gate.
"""

import os

LINE = 'Sorry I missed 9 AM: I joined on time, just the wrong call, and presented to three silent strangers for ten minutes.'
MAX_CHARS = 120


def validate(candidate):
    if candidate.strip() != candidate:
        raise SystemExit("trim the line before sending it")
    if len(candidate.splitlines()) != 1:
        raise SystemExit("exactly one line")
    if "\t" in candidate:
        raise SystemExit("no tabs, spaces only")
    if any(ord(char) < 32 or ord(char) == 127 for char in candidate):
        raise SystemExit("no control characters")
    if not candidate.isascii():
        raise SystemExit("plain ASCII only")
    if "  " in candidate:
        raise SystemExit("single spaces only")
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise SystemExit("the gate is 1 to 120 characters")
    return candidate


def run():
    text = validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(text + "\n")
    print(text)
    print("length:", len(text), "characters, strangers informed")


if __name__ == "__main__":
    run()
