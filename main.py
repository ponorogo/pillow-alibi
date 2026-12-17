#!/usr/bin/env python3
"""Write the pillow's one-line alibi to the entry file."""

import os
from pathlib import Path

# The pillow pleads its defense: the cold-side wake-up trick backfired
# as a feature, so the sleeper hugged it tighter instead of getting up.
ENTRY = (
    "In my defense, when your alarm rang I flipped to my cold side "
    "to wake you — you hugged me tighter and thanked me for the air-conditioning."
)

MAX_LENGTH = 160


def main() -> None:
    if len(ENTRY) > MAX_LENGTH:
        raise ValueError(f"Entry is {len(ENTRY)} characters; limit is {MAX_LENGTH}.")

    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
