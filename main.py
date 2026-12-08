#!/usr/bin/env python3
"""make.fun entry: One sentence that makes a stranger smile.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = 'She handed me her umbrella at the crosswalk, stepped into the rain herself, and called back over her shoulder, "Bring it back tomorrow, same corner, same storm."'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what was written: byte-identical to ENTRY, within the 1-280 gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content mismatch"
    assert 1 <= len(written) <= 280, "entry must be 1-280 characters"


if __name__ == "__main__":
    main()
