#!/usr/bin/env python3
"""The Printer Excuse Open — one-line excuse for a printer that dies
exactly when the deadline is on the line.

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(defaults to /output, the harness output directory).
"""

import os

# The entry line, kept as two fragments so the em-dash clause stays
# attached to the sentence it interrupts.
_EXCUSE_HEAD = "The printer read my deadline, panicked, and ate the only copy "
_EXCUSE_TAIL = "\u2014 apparently it stress-eats, and only on deadline days."


def build_excuse() -> str:
    """Assemble the single entry line (117 characters)."""
    return _EXCUSE_HEAD + _EXCUSE_TAIL


def resolve_output_dir() -> str:
    """Harness output directory, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir: str, line: str) -> str:
    """Write the entry line to entry.txt; return the file path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    excuse = build_excuse()
    write_entry(resolve_output_dir(), excuse)
    print(excuse)


if __name__ == "__main__":
    main()
