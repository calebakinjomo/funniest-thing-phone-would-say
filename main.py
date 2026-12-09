#!/usr/bin/env python3
"""The funniest thing your phone would say — make.fun entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
"""
import os

LINE = "I've watched you type and delete 'I miss you' 47 times. Just send it, coward."

MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the entry gate: 1-200 chars, not whitespace-only.

    Fail loudly here instead of silently writing an invalid entry.
    """
    if not line.strip() or len(line) > MAX_CHARS:
        raise ValueError("entry line must be 1-200 non-whitespace chars")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no newline characters)")
    return line

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(LINE) + "\n")
    # Read back and confirm the written bytes are exactly the entry.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        raise ValueError("entry file does not match expected bytes")

if __name__ == "__main__":
    main()
