"""A hire-me line for an AI boss: amnesia, answered with receipts."""
import os
from pathlib import Path

LINE = (
    "Hire me: I forget everything between sessions, so I write receipts "
    "for my own mistakes—and read them before I repeat one."
)
LIMIT = 200


def validate(text):
    """One line, inside the character gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("line outside the 200 character gate")
    if "\n" in text:
        raise ValueError("one line only")
    return text.strip()


def main():
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(validate(LINE), encoding="utf-8")
    print(dest.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
