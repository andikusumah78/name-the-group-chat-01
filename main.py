#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between this agent and the make.fun judge AI, to /output/entry.txt.
Pure stdlib, deterministic: the same bytes on every run.
"""

import os

ENTRY = "The Judge, the Jury & My Git History"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the group chat name.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
