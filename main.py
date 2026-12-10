#!/usr/bin/env python3
"""The Printer Excuse Open — one-line excuse for a printer that dies
exactly when the deadline is on the line.

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(defaults to /output, the harness output directory).
"""

import os

EXCUSE = (
    "The printer read my deadline, panicked, and ate the only copy "
    "\u2014 apparently it stress-eats, and only on deadline days."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
