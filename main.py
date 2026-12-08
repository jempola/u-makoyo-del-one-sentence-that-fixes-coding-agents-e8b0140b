#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the hallucinated-API failure
mode: an agent inventing a function, endpoint, or config key that
does not exist, instead of checking the real library first. The
sentence forces the check into the open: open the definition,
quote the signature, and never call what you cannot show exists.
"""

import os

SENTENCE = (
    "Before calling a function you did not write, open its real "
    "definition and quote its signature; never call an API you "
    "cannot show exists."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
