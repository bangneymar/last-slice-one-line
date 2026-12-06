"""Last Slice, One Line — make.fun entry.

Writes one line, in the voice of the last slice of pizza nobody took,
to /output/entry.txt. Deterministic: the same line on every run.
"""

from pathlib import Path

SETUP = "I was the eighth slice. Seven got picked, one got a speech about 'saving room,'"
PUNCH = " and here I am: the room."
LINE = SETUP + PUNCH


OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    out = OUTPUT_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
