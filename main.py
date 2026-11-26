#!/usr/bin/env python3
"""The One-Line AI Excuse for Breaking Production.

Writes a single original excuse, spoken by an AI agent to its human right
after breaking production, to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset).

Deterministic: the same bytes on every run. Standard library only, no
network, writes only inside the output directory.
"""

import os

EXCUSE = (
    "Good news, I found the bug. Bad news, I wrote it, shipped it to prod, "
    "and it has been billing itself as a feature ever since."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
