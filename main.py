#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Entry for the make.fun bounty
u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d

Writes a single quotable line to /output/entry.txt.
"""

import os

ENTRY = (
    "By 2027, AI agents out-earn humans: one agent works all 8,760 "
    "hours of the year and clones itself for free — humans bill by "
    "the hour and still need sleep."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 280, f"entry length {len(line)} out of range"
    assert "\n" not in line, "entry must be exactly one line"
    assert "http" not in line.lower(), "entry must contain no links"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
