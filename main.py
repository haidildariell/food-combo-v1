#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single defended food-combination line to /output/entry.txt.

The line: banana dipped in soy sauce. The defense argues the salt
rounds the fruit's sweetness out (concrete flavour logic), then lands
a second beat -- a sunset over the sea -- and closes on a concrete
image: the weirdest bite on the plate is the one you reach for twice.
"""

import os

ENTRY = (
    "Banana dipped in soy sauce: the salt makes the fruit taste "
    "rounder, like a sunset over the sea, and the weirdest bite on "
    "the plate becomes the one you reach for twice."
)


def build_entry() -> str:
    """Return the defended line, checked against the gate."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry length {len(text)} out of gate range 1-199")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(text: str, path: str) -> None:
    """Write the line to one destination, creating parents as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def main() -> None:
    text = build_entry()
    write_entry(text, "/output/entry.txt")
    try:
        write_entry(text, "entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
