#!/usr/bin/env python3
"""Technical Debt, Excellent Grammar — a hot take on AI coding agents.

Writes the single-sentence entry to /output/entry.txt.
Stdlib only.
"""
import os

LINE = (
    "Most AI-agent code is technical debt with excellent grammar: "
    "it compiles, it demos, and it quietly mortgages every future change."
)


def main():
    # Gate: one line, 1-199 characters, no hedging, no newline.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
