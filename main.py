#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry line to /output/entry.txt. The line is one context
sentence (the room) plus the direct-speech blurt, 86 characters total.
"""

ENTRY = 'During the moment of silence for my grandma, I said, "Wait \u2014 did anyone feed the cat?"'


def validate(text: str) -> str:
    """Enforce the sealed gate before writing: UTF-8, 1-140 chars, not blank."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    import os

    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
