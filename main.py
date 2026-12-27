"""Entry program: validates the one-line excuse and writes it to /output/entry.txt."""

import os

ENTRY_LINE = "Forgot it again: I shaved my 6-year beard at 7:40, Face ID disowned me, my wife asked for ID, and my password retired with the beard."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_LENGTH = 140


def validate(line):
    """Raise ValueError when line is not a usable entry line."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line contains a newline or carriage return")
    if len(line) > MAX_LENGTH:
        raise ValueError("entry line is longer than 140 characters")


def main():
    validate(ENTRY_LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(len(ENTRY_LINE))


if __name__ == "__main__":
    main()