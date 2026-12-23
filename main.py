"""One word for Wi-Fi speed right now, plus a note of eight words or fewer.

The word does the heavy lifting: molasses is slow, sticky, and impossible
to hurry. The note then turns that slowness into a small time joke about
a video call, so the whole entry lands in a single glance.
"""

import os
from pathlib import Path

WORD = "Molasses."
NOTE = "My video call ages faster than me."
ENTRY = f"{WORD} {NOTE}"


def validate(entry: str) -> str:
    """Check the format: one word, then a note of at most eight words."""
    if not entry.strip() or "\n" in entry:
        raise ValueError("entry must be one non-empty line")
    if len(entry) > 180:
        raise ValueError(f"entry is {len(entry)} chars, limit is 180")
    if len(WORD.split()) != 1:
        raise ValueError("the opening must be exactly one word")
    if len(NOTE.split()) > 8 or len(NOTE) > 100:
        raise ValueError("note must be eight words and 100 chars or fewer")
    return entry


def output_path() -> Path:
    """Use /output in the grader sandbox, ./output when run locally."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if root.parent.exists() and os.access(root.parent, os.W_OK):
        return root / "entry.txt"
    return Path("output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
