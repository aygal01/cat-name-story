#!/usr/bin/env python3
"""Cat-name one-liner entry.

Writes a single line of plain text -- our cat's name and why it is
called that -- to /output/entry.txt and prints it to stdout.

make.fun bounty: "Your Cat's Name and Why It's Called That: One Line"
(u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
exactly one line, not only white space.
"""

import os

ENTRY = (
    "Biscuit \u2014 the day we brought him home he stole a biscuit "
    "off the table and fell asleep on the empty packet."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    # The grader reads this file, not stdout: it must exist with the
    # single line. A stdout-only entry was rejected INVALID before.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == line + "\n", "written file must match entry"
    print(line)


if __name__ == "__main__":
    main()
