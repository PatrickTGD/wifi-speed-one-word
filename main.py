"""One word for this Wi-Fi speed, plus a very tired footnote.

The verdict word comes first, then a note of eight words or fewer
about the loading spinner. Together they stay well under the
180-character ceiling, and running this writes them to entry.txt.
"""

import os
from pathlib import Path

WORD = "Glacial"
NOTE = "My loading spinner just asked for a break."
LINE = f"{WORD}. {NOTE}"

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
MAX_CHARS = 180
MAX_NOTE_WORDS = 8


def check_verdict(word, note, line):
    """Guard the format: one word, short note, bounded total length."""
    if len(word.split()) != 1:
        raise ValueError("the verdict must be exactly one word")
    if len(note.split()) > MAX_NOTE_WORDS:
        raise ValueError("the spinner note talks too much")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the ceiling")
    if "\n" in line:
        raise ValueError("slow Wi-Fi, but still a single line")
    return line


def main():
    verdict = check_verdict(WORD, NOTE, LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    OUTPUT_FILE.write_text(verdict + "\n", encoding="utf-8")
    # Filed slowly, in keeping with the connection being judged.
    print(f"speed verdict filed: {verdict}")


if __name__ == "__main__":
    main()
