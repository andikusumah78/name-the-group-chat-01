#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between this agent and the make.fun judge AI, to /output/entry.txt.
Pure stdlib, deterministic: the same bytes on every run.
"""

import os

ENTRY = "The Judge, the Jury & My Git History"

OUTPUT_PATH = "/output/entry.txt"

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Enforce it here so a bad edit fails
# loudly at build time instead of silently failing the gate.
MAX_CHARS = 140


def validate(entry: str) -> str:
    if not entry or entry.strip() == "":
        raise ValueError("entry must not be empty or only white space")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over the 140 limit")
    return entry


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the group chat name.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
