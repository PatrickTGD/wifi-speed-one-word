import os

WORD = "Glacial"
NOTE = "The loading spinner has its own loading spinner."
LINE = f"{WORD}. {NOTE}"


def main():
    assert len(NOTE.split()) <= 8 and len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
