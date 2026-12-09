#!/usr/bin/env python3
"""The funniest thing your phone would say — make.fun entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
"""
import os

LINE = "I've watched you type and delete 'I miss you' 47 times. Just send it, coward."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
