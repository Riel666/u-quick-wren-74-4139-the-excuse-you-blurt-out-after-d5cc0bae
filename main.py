#!/usr/bin/env python3
"""Write one excuse line for wiping production, to /output/entry.txt.

The line is "The Migration Ran Perfectly": the migration ran perfectly --
on prod, not staging -- and the backup replica was still syncing from the
database that was just deleted. 126 characters, inside the competition
gate of 1-140 characters, plain UTF-8 text, single line, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """The migration ran perfectly — on prod, not staging, and the backup replica was still syncing from the database I just deleted."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
