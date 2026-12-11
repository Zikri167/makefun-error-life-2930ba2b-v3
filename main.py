#!/usr/bin/env python3
"""Write one deadpan real-life error message to /output/entry.txt.

Format contract:
- exactly one sentence
- at most 25 words
- at most 180 characters
- opens with a realistic deadpan error/status code (0x + 8 hex digits)
"""

import re
import sys
from pathlib import Path

ENTRY = "0x00000000: Operation completed successfully; you still forgot why you opened the fridge."
OUTPUT_PATH = Path("/output/entry.txt")

MAX_WORDS = 25
MAX_CHARS = 180
MIN_CHARS = 80
TARGET_MAX_CHARS = 92
CODE_PATTERN = re.compile(r"^0x[0-9A-Fa-f]{8}:\s")
SUCCESS_CODE_PATTERN = re.compile(r"^0x0{8}:\s")
SUCCESS_PHRASE = "Operation completed successfully"
HUMAN_FAILURE = "you still forgot why you opened the fridge."


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks the format contract."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if not MIN_CHARS <= len(text) <= TARGET_MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, target band is {MIN_CHARS}-{TARGET_MAX_CHARS}"
        )
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    if not CODE_PATTERN.match(text):
        raise ValueError("entry must open with a 0x + 8-hex-digit status code")
    if not SUCCESS_CODE_PATTERN.match(text):
        raise ValueError("success paradox needs the all-zero success code 0x00000000")
    # The joke's mechanics: system declares success, human still failed,
    # and the sentence lands plainly on opening the fridge.
    if SUCCESS_PHRASE not in text:
        raise ValueError("entry must declare the operation succeeded")
    if not text.endswith(HUMAN_FAILURE):
        raise ValueError("entry must end on the human forgetting the fridge")
    # One sentence: exactly one sentence-ending period, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with a period")
    if any(mark in text for mark in ("!", "?")):
        raise ValueError("entry must stay deadpan: no ! or ?")


def main() -> int:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back and fail loudly unless the file holds exactly the entry.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError(f"output mismatch: file holds {written!r}")
    validate(written.strip())
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
