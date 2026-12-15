#!/usr/bin/env python3
"""Write one funny excuse for running late today.

The competition gate reads a single UTF-8 text file of 1 to 200
characters from the output directory. This program is deliberately
deterministic and uses only the Python standard library.
"""

import os
from pathlib import Path


# The joke in one breath: alarm, cat, legal mattress, parole. The final
# word is the twist, so the line lands on first read with no setup.
ENTRY = (
    "My alarm went off, my cat sat on my face, and legally I became "
    "a mattress until she granted me parole."
)


def main() -> None:
    # Guard the gate's limits here so a future edit cannot silently break
    # the entry: one line, non-blank, at most 200 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY.strip()) <= 200

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
