#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun program/v1 entry.

Writes a single-sentence excuse for missing the morning standup
meeting to /output/entry.txt (1-180 chars, UTF-8, per the gate).
"""
import os

EXCUSE = (
    "Sorry I missed standup - my cat walked across my keyboard, "
    "joined the call as me, and has been nodding along to the "
    "sprint plan for twenty minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
