#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line describing the cat to /output/entry.txt.
The line is embedded here; nothing is read from the network, the
environment, or any file outside this repository.
"""

import os

LINE = (
    "Mitu, my one-eyed tabby, knocks my glasses off the nightstand at "
    "4 a.m. sharp, then sits on my warm pillow like the landlord "
    "collecting rent — and she pays in hairballs."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Write the single line, no trailing newline, UTF-8.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
