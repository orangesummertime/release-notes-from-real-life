#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line to /output/entry.txt.
Python 3.13, standard library only.
"""

import os
import stat

LINE = (
    "v2.4.1 — Fixed: 3 a.m. wake-up rescheduled to 6:30 a.m. "
    "Known issue: the chair is now a wardrobe; the gym membership "
    "is still on v0.0.1."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 160:
        raise ValueError(f"entry line must be 1-160 chars, got {len(line)}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
