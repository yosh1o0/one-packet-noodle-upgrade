"""Write the entry text for the one-packet noodle upgrade contest.

The entry is one English sentence of at most 180 characters naming a
single practical upgrade for instant noodles.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Whisk a spoon of peanut butter, chili crisp, and lime into the hot broth, crown it with a jammy egg and scallions, and one packet suddenly eats like a noodle bar made it."

assert len(ENTRY_TEXT) <= 180
assert "\n" not in ENTRY_TEXT and ENTRY_TEXT.count(".") == 1


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
